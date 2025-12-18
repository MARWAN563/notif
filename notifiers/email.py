import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailNotifier:
    def __init__(self, smtp_server, smtp_port, email, password):
        if not all([smtp_server, smtp_port, email, password]):
            raise ValueError("SMTP server, port, email, and password must be provided for EmailNotifier.")
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.email = email
        self.password = password

    def send_alert(self, to_email, subject, message):
        try:
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject

            msg.attach(MIMEText(message, 'plain'))

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email, self.password)
                server.send_message(msg)
                print(f"Email alert sent successfully to {to_email}")
                return True
        except Exception as e:
            print(f"Error sending email alert: {e}")
            return False