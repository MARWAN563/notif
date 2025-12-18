import unittest
from modules.analyzer import MessageAnalyzer

class TestMessageAnalyzer(unittest.TestCase):
    def setUp(self):
        self.keywords = ["suspended", "stoppage", "disabled"]
        self.senders = ["googleads-noreply@google.com", "ads-noreply@google.com"]
        self.analyzer = MessageAnalyzer(self.keywords, self.senders)

    def test_is_google_ads_sender_true(self):
        self.assertTrue(self.analyzer.is_google_ads_sender("Google Ads <googleads-noreply@google.com>"))
        self.assertTrue(self.analyzer.is_google_ads_sender("ads-noreply@google.com"))

    def test_is_google_ads_sender_false(self):
        self.assertFalse(self.analyzer.is_google_ads_sender("other@example.com"))
        self.assertFalse(self.analyzer.is_google_ads_sender(None))
        self.assertFalse(self.analyzer.is_google_ads_sender(""))

    def test_detect_suspension_true(self):
        self.assertTrue(self.analyzer.detect_suspension("Your account is suspended", "Body content"))
        self.assertTrue(self.analyzer.detect_suspension("Subject", "Your account has a stoppage"))
        self.assertTrue(self.analyzer.detect_suspension("Disabled Account", "Body"))
        self.assertTrue(self.analyzer.detect_suspension("ACCOUNT SUSPENDED", "Body")) # Case insensitive

    def test_detect_suspension_false(self):
        self.assertFalse(self.analyzer.detect_suspension("Normal email", "No issues here"))
        self.assertFalse(self.analyzer.detect_suspension(None, None))
        self.assertFalse(self.analyzer.detect_suspension("", ""))

    def test_extract_account_info_with_id_and_reason(self):
        body = "Your Google Ads Account 123-456-7890 has been suspended. Reason for suspension: Policy violation."
        account_id, reason = self.analyzer.extract_account_info(body)
        self.assertEqual(account_id, "123-456-7890")
        self.assertEqual(reason, "Policy violation.")

    def test_extract_account_info_with_id_only(self):
        body = "Account ID: 987-654-3210. Your account is disabled."
        account_id, reason = self.analyzer.extract_account_info(body)
        self.assertEqual(account_id, "987-654-3210")
        self.assertEqual(reason, "Not specified")

    def test_extract_account_info_no_id_no_reason(self):
        body = "Some random email content without an account ID or reason."
        account_id, reason = self.analyzer.extract_account_info(body)
        self.assertIsNone(account_id)
        self.assertEqual(reason, "Not specified")

    def test_extract_account_info_empty_body(self):
        account_id, reason = self.analyzer.extract_account_info(None)
        self.assertIsNone(account_id)
        self.assertEqual(reason, "Not specified")
        account_id, reason = self.analyzer.extract_account_info("")
        self.assertIsNone(account_id)
        self.assertEqual(reason, "Not specified")

if __name__ == '__main__':
    unittest.main()
