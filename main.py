import time
import os
import yaml
import logging
from dotenv import load_dotenv

from modules.gmail_fetcher import GmailMonitor
from modules.analyzer import MessageAnalyzer
from modules.state_manager import StateManager
from notifiers.email import EmailNotifier
from notifiers.telegram import TelegramNotifier
from notifiers.formatter import format_alert_message

# Load environment variables from .env file
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_config(config_path='config.yaml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def main():
    logging.info("Starting Google Ads Account Monitor and Alert System...")

    config = load_config()

    # Initialize components
    state_manager = StateManager()
    gmail_monitor = GmailMonitor(credentials_path=os.getenv("GMAIL_CREDENTIALS_PATH", config['gmail']['credentials_path']))
    message_analyzer = MessageAnalyzer(
        keywords=config['keywords'],
        senders=["googleads-noreply@google.com", "ads-noreply@google.com"] # Add more if needed
    )

    email_notifier = None
    if config['notifications']['email']['enabled']:
        try:
            email_notifier = EmailNotifier(
                smtp_server=os.getenv("SMTP_SERVER", config['notifications']['email']['smtp_server']),
                smtp_port=int(os.getenv("SMTP_PORT", config['notifications']['email']['smtp_port'])),
                email=os.getenv("SMTP_EMAIL"),
                password=os.getenv("SMTP_PASSWORD")
            )
        except (ValueError, TypeError) as e:
            logging.error(f"Email Notifier not initialized: {e}. Please check .env or config.yaml.")
            email_notifier = None

    telegram_notifier = None
    if config['notifications']['telegram']['enabled']:
        try:
            telegram_notifier = TelegramNotifier(
                bot_token=os.getenv("TELEGRAM_BOT_TOKEN"),
                chat_id=os.getenv("TELEGRAM_CHAT_ID", config['notifications']['telegram']['chat_id'])
            )
        except ValueError as e:
            logging.error(f"Telegram Notifier not initialized: {e}. Please check .env or config.yaml.")
            telegram_notifier = None
    
    # Ensure at least one notifier is enabled if enabled in config
    if (config['notifications']['email']['enabled'] and email_notifier is None) or \
       (config['notifications']['telegram']['enabled'] and telegram_notifier is None):
        logging.warning("No notifiers are active despite being enabled in configuration. Please check your setup.")

    check_interval = int(os.getenv("CHECK_INTERVAL", config['gmail']['check_interval']))

    while True:
        try:
            last_checked_timestamp = state_manager.get_last_checked_timestamp()
            logging.info(f"Checking for new messages since: {last_checked_timestamp}")

            new_messages = gmail_monitor.get_new_messages(after_timestamp=last_checked_timestamp)
            logging.info(f"Found {len(new_messages)} new messages.")

            for message in new_messages:
                parsed_content = gmail_monitor.parse_message_content(message)
                
                # Mark message as read to avoid re-processing in next run, but only after processing
                # This logic could be improved; for now, we process and then mark as read implicitly
                # by updating the last_checked_timestamp. The 'is:unread' query helps.

                if message_analyzer.is_google_ads_sender(parsed_content['from']):
                    logging.info(f"Processing message from Google Ads sender: {parsed_content['subject']}")
                    if message_analyzer.detect_suspension(parsed_content['subject'], parsed_content['body']):
                        account_id, reason = message_analyzer.extract_account_info(parsed_content['body'])
                        logging.warning(f"!!!! Detected potential Google Ads account issue for Account ID: {account_id} !!!!")

                        # Check if notification for this message_id was already sent
                        if not state_manager.was_notification_sent(parsed_content['id']):
                            alert_message = format_alert_message(
                                account_id=account_id,
                                alert_type="Account Suspension/Stoppage",
                                reason=reason,
                                email_link=parsed_content['link'],
                                timestamp=parsed_content['timestamp']
                            )

                            if email_notifier and config['notifications']['email']['enabled']:
                                to_email = os.getenv("EMAIL_TO", config['notifications']['email']['to_email'])
                                if to_email:
                                    subject = f"Google Ads Alert: {account_id}"
                                    email_notifier.send_alert(to_email=to_email, subject=subject, message=alert_message)
                                else:
                                    logging.error("Email 'to_email' is not configured.")

                            if telegram_notifier and config['notifications']['telegram']['enabled']:
                                telegram_notifier.send_alert_sync(message=alert_message)

                            state_manager.log_notification(parsed_content['id'], "suspension_alert")
                            logging.info(f"Notification sent and logged for message ID: {parsed_content['id']}")
                        else:
                            logging.info(f"Notification for message ID: {parsed_content['id']} already sent. Skipping.")
            
            # Update the last checked timestamp to now after processing all messages
            state_manager.update_last_checked_timestamp(time.time())
            logging.info(f"Finished checking. Next check in {check_interval} seconds.")

        except Exception as e:
            logging.error(f"An error occurred in the main loop: {e}", exc_info=True)
        
        time.sleep(check_interval)

if __name__ == "__main__":
    main()
