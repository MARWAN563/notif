import base64
import requests
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os

# ====== CONFIG ======
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

TELEGRAM_BOT_TOKEN = "PUT_YOUR_BOT_TOKEN"
TELEGRAM_CHAT_ID = "PUT_YOUR_CHAT_ID"

KEYWORDS = [
    "account suspended",
    "payment issue",
    "policy violation",
    "google ads"
]

# ====================

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": msg}
    requests.post(url, data=data)

def gmail_auth():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    return build('gmail', 'v1', credentials=creds)

def check_emails():
    service = gmail_auth()

    query = 'from:(ads-noreply@google.com)'
    results = service.users().messages().list(
        userId='me', q=query, maxResults=5
    ).execute()

    messages = results.get('messages', [])

    for msg in messages:
        msg_data = service.users().messages().get(
            userId='me', id=msg['id'], format='full'
        ).execute()

        payload = msg_data['payload']
        headers = payload.get("headers", [])

        subject = ""
        for h in headers:
            if h["name"] == "Subject":
                subject = h["value"]

        body = ""
        if 'data' in payload.get('body', {}):
            body = base64.urlsafe_b64decode(
                payload['body']['data']
            ).decode('utf-8', errors='ignore')

        text = (subject + " " + body).lower()

        for kw in KEYWORDS:
            if kw.lower() in text:
                send_telegram(f"🚨 Google Ads Alert:\nKeyword: {kw}\nSubject: {subject}")
                break

if __name__ == "__main__":
    check_emails()
