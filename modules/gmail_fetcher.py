import os
import pickle
import base64
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

class GmailMonitor:
    def __init__(self, credentials_path='credentials.json'):
        self.credentials_path = credentials_path
        self.service = self._get_gmail_service()

    def _get_gmail_service(self):
        """Shows basic usage of the Gmail API.
        Reads the user's Gmail inbox.
        """
        creds = None
        # The file token.pickle stores the user's access and refresh tokens, and is
        # created automatically when the authorization flow completes for the first
        # time.
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)
        # If there are no (valid) credentials available, let the user log in.
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES)
                creds = flow.run_local_server(port=0)
            # Save the credentials for the next run
            with open('token.pickle', 'wb') as token:
                pickle.dump(creds, token)
        try:
            service = build('gmail', 'v1', credentials=creds)
            return service
        except HttpError as error:
            print(f'An error occurred: {error}')
            return None

    def get_new_messages(self, after_timestamp=None):
        messages = []
        query = "is:unread" # Start by looking for unread messages

        if after_timestamp:
            # Gmail API uses seconds since epoch
            query += f" after:{int(after_timestamp)}"

        try:
            # Request unread messages
            response = self.service.users().messages().list(userId='me', q=query).execute()
            message_ids = []
            if 'messages' in response:
                message_ids.extend(response['messages'])

            # Handle pagination
            while 'nextPageToken' in response:
                page_token = response['nextPageToken']
                response = self.service.users().messages().list(userId='me', q=query, pageToken=page_token).execute()
                if 'messages' in response:
                    message_ids.extend(response['messages'])
            
            # Fetch full message details for each ID
            for msg_id in message_ids:
                msg = self.service.users().messages().get(userId='me', id=msg_id['id'], format='full').execute()
                messages.append(msg)
            
        except HttpError as error:
            print(f"An error occurred while fetching messages: {error}")
            # Implement exponential backoff for rate limiting
            if error.resp.status == 429: # Too Many Requests
                time.sleep(60) # Wait for a minute before retrying
                return self.get_new_messages(after_timestamp) # Recursive retry
            return []
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return []
            
        return messages

    def parse_message_content(self, message):
        headers = {header['name']: header['value'] for header in message['payload']['headers']}
        subject = headers.get('Subject', '')
        from_email = headers.get('From', '')

        body = ""
        if 'parts' in message['payload']:
            for part in message['payload']['parts']:
                if part['mimeType'] == 'text/plain' and 'body' in part and 'data' in part['body']:
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    break
                elif part['mimeType'] == 'text/html' and 'body' in part and 'data' in part['body']:
                    # Optionally parse HTML or just use it as is. For keyword detection, plain text is usually sufficient.
                    html_body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    # A very basic HTML to text conversion for keyword analysis.
                    # For robust parsing, consider a library like BeautifulSoup.
                    body = re.sub('<[^<]+?>', '', html_body) 
                    break
        elif 'body' in message['payload'] and 'data' in message['payload']['body']:
            body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode('utf-8')
        
        # Construct a link to the email. This is a heuristic and might not work for all Gmail setups or messages.
        # A more robust solution might involve parsing the 'Message-ID' header and constructing a search query URL.
        email_link = f"https://mail.google.com/mail/u/0/#inbox/{message['id']}"

        return {
            'id': message['id'],
            'threadId': message['threadId'],
            'subject': subject,
            'from': from_email,
            'body': body,
            'link': email_link,
            'timestamp': int(message['internalDate']) / 1000 # Convert milliseconds to seconds
        }
