import re

class MessageAnalyzer:
    def __init__(self, keywords, senders):
        self.keywords = [keyword.lower() for keyword in keywords]
        self.senders = [sender.lower() for sender in senders]

    def is_google_ads_sender(self, from_email):
        if not from_email:
            return False
        return any(sender in from_email.lower() for sender in self.senders)

    def detect_suspension(self, subject, body):
        if not subject and not body:
            return False
        
        subject = subject.lower() if subject else ""
        body = body.lower() if body else ""

        for keyword in self.keywords:
            if keyword in subject or keyword in body:
                return True
        return False

    def extract_account_info(self, body):
        if not body:
            return None, None

        # Regex to find Google Ads Account ID (e.g., 123-456-7890)
        account_id_match = re.search(r'\b\d{3}-\d{3}-\d{4}\b', body)
        account_id = account_id_match.group(0) if account_id_match else None

        # Simple way to extract a reason - look for a line starting with "Reason:"
        reason_match = re.search(r'Reason for suspension:\s*(.*)', body, re.IGNORECASE)
        reason = reason_match.group(1).strip() if reason_match else "Not specified"

        return account_id, reason
