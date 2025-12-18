import unittest
import time
from notifiers.formatter import format_alert_message

class TestNotifiers(unittest.TestCase):
    def test_format_alert_message(self):
        account_id = "123-456-7890"
        alert_type = "Account Suspended"
        reason = "Policy violation"
        email_link = "http://example.com/email"
        timestamp = time.time()
        
        formatted_message = format_alert_message(account_id, alert_type, reason, email_link, timestamp)
        
        self.assertIn("🚨 GOOGLE ADS ALERT 🚨", formatted_message)
        self.assertIn(f"Type: {alert_type}", formatted_message)
        self.assertIn(f"Account: {account_id}", formatted_message)
        self.assertIn(f"Reason: {reason}", formatted_message)
        self.assertIn(f"View Email: {email_link}", formatted_message)
        
        # Test with None values
        formatted_message_none = format_alert_message(None, "Test Type", None, "http://example.com/none", timestamp)
        self.assertIn("Account: N/A", formatted_message_none)
        self.assertIn("Reason: Not specified", formatted_message_none)

if __name__ == '__main__':
    unittest.main()
