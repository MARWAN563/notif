# Product Requirements Document (PRD)
## Gmail Google Ads Account Monitor & Alert System

---

## 1. Overview

### 1.1 Product Description
An automated monitoring system that continuously checks Gmail for Google Ads notifications, specifically detecting account suspension or stoppage messages, and sends immediate alerts via WhatsApp or Telegram.

### 1.2 Business Objective
Enable real-time awareness of Google Ads account issues to minimize downtime and allow rapid response to account problems.

### 1.3 Target Users
- Digital marketers managing Google Ads campaigns
- Agency account managers
- Business owners running Google Ads

---

## 2. Core Requirements

### 2.1 Functional Requirements

#### FR-1: Gmail Monitoring
- **FR-1.1**: Continuously poll Gmail inbox for new messages (configurable interval, default: 60 seconds)
- **FR-1.2**: Authenticate securely with Gmail API using OAuth 2.0
- **FR-1.3**: Track last checked timestamp to avoid duplicate processing
- **FR-1.4**: Handle Gmail API rate limits gracefully

#### FR-2: Message Analysis
- **FR-2.1**: Filter messages from Google Ads senders (e.g., `googleads-noreply@google.com`)
- **FR-2.2**: Scan message subject and body for keywords:
  - "suspended"
  - "suspension"
  - "stopped"
  - "disabled"
  - "policy violation"
  - "account closed"
- **FR-2.3**: Extract relevant information:
  - Account ID
  - Reason for suspension/stoppage
  - Timestamp of detection

#### FR-3: Notification System
- **FR-3.1**: Send WhatsApp notification with account details
- **FR-3.2**: Alternatively, send Telegram message/call
- **FR-3.3**: Include in notification:
  - Alert type (suspension/stoppage)
  - Account identifier
  - Brief reason if available
  - Link to original email
  - Timestamp of detection
- **FR-3.4**: Support configurable notification preferences (WhatsApp only, Telegram only, or both)

#### FR-4: Error Handling & Reliability
- **FR-4.1**: Implement automatic retry logic for failed API calls
- **FR-4.2**: Log all errors with timestamp and context
- **FR-4.3**: Continue operation after non-critical errors
- **FR-4.4**: Send system health notifications if monitoring stops

### 2.2 Non-Functional Requirements

#### NFR-1: Performance
- Message checking latency: < 2 minutes from email arrival
- Notification delivery: < 10 seconds after detection

#### NFR-2: Reliability
- System uptime: 99.5% availability
- Zero missed critical notifications

#### NFR-3: Security
- Secure credential storage (environment variables or secret manager)
- OAuth 2.0 token encryption
- No plaintext password storage

#### NFR-4: Scalability
- Support monitoring multiple Gmail accounts
- Handle up to 1000 emails per day per account

---

## 3. Technical Architecture

### 3.1 Technology Stack

#### Backend
- **Language**: Python 3.9+
- **Framework**: Async/await for concurrent operations

#### APIs & Services
- **Gmail API**: Google Workspace Gmail API v1
- **WhatsApp**: 
  - Option A: Twilio WhatsApp API
  - Option B: WhatsApp Business API
- **Telegram**: Telegram Bot API

#### Infrastructure
- **Hosting**: 
  - Option A: Cloud VM (AWS EC2, Google Compute Engine, DigitalOcean)
  - Option B: Container (Docker on any platform)
  - Option C: Serverless (AWS Lambda with CloudWatch Events)
- **Database**: SQLite or PostgreSQL for state management
- **Logging**: Python logging module with file rotation

### 3.2 System Components

```
┌─────────────────────────────────────────────────────┐
│                  Main Monitor Loop                  │
│         (Runs continuously with sleep)              │
└──────────────┬──────────────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────┐
│              Gmail API Client                       │
│  - Authenticate                                     │
│  - Fetch new messages                               │
│  - Parse message content                            │
└──────────────┬──────────────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────┐
│           Message Analyzer                          │
│  - Filter by sender                                 │
│  - Detect keywords                                  │
│  - Extract account info                             │
└──────────────┬──────────────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────┐
│         Notification Dispatcher                     │
│  - Format alert message                             │
│  - Send via WhatsApp/Telegram                       │
│  - Log notification status                          │
└─────────────────────────────────────────────────────┘
```

---

## 4. Implementation Steps

### Phase 1: Setup & Authentication (Week 1)

#### Step 1.1: Environment Setup
- [ ] Create Python virtual environment
- [ ] Install dependencies:
  ```bash
  pip install google-auth google-auth-oauthlib google-auth-httplib2
  pip install google-api-python-client
  pip install twilio  # for WhatsApp
  pip install python-telegram-bot  # for Telegram
  ```

#### Step 1.2: Gmail API Setup
- [ ] Create Google Cloud Project
- [ ] Enable Gmail API
- [ ] Create OAuth 2.0 credentials (Desktop app)
- [ ] Download `credentials.json`
- [ ] Implement OAuth flow and token storage
- [ ] Test basic Gmail connection

#### Step 1.3: WhatsApp Setup
- [ ] Create Twilio account
- [ ] Get WhatsApp-enabled phone number
- [ ] Save Account SID and Auth Token
- [ ] Test message sending

#### Step 1.4: Telegram Setup
- [ ] Create Telegram bot via @BotFather
- [ ] Get bot token
- [ ] Get your chat ID (use @userinfobot)
- [ ] Test message sending

### Phase 2: Core Monitoring Logic (Week 2)

#### Step 2.1: Gmail Fetcher Module
```python
# gmail_fetcher.py
class GmailMonitor:
    def __init__(self, credentials_path):
        # Initialize Gmail API client
        pass
    
    def get_new_messages(self, after_timestamp):
        # Fetch messages after timestamp
        # Filter by sender (Google Ads)
        pass
    
    def parse_message_content(self, message_id):
        # Get full message content
        # Extract subject and body
        pass
```

#### Step 2.2: Message Analyzer Module
```python
# analyzer.py
class MessageAnalyzer:
    KEYWORDS = ['suspended', 'stopped', 'disabled', ...]
    GOOGLE_ADS_SENDERS = ['googleads-noreply@google.com', ...]
    
    def is_google_ads_sender(self, email):
        pass
    
    def detect_suspension(self, subject, body):
        # Check for suspension keywords
        pass
    
    def extract_account_info(self, content):
        # Parse account ID and details
        pass
```

#### Step 2.3: State Management
```python
# state_manager.py
class StateManager:
    def __init__(self, db_path='monitor_state.db'):
        # Initialize SQLite connection
        pass
    
    def get_last_checked_timestamp(self):
        pass
    
    def update_last_checked_timestamp(self, timestamp):
        pass
    
    def log_notification(self, message_id, alert_type):
        pass
```

### Phase 3: Notification System (Week 2-3)

#### Step 3.1: WhatsApp Notifier
```python
# notifiers/whatsapp.py
from twilio.rest import Client

class WhatsAppNotifier:
    def __init__(self, account_sid, auth_token, from_number):
        self.client = Client(account_sid, auth_token)
        self.from_number = from_number
    
    def send_alert(self, to_number, message):
        # Send WhatsApp message via Twilio
        pass
```

#### Step 3.2: Telegram Notifier
```python
# notifiers/telegram.py
from telegram import Bot

class TelegramNotifier:
    def __init__(self, bot_token, chat_id):
        self.bot = Bot(token=bot_token)
        self.chat_id = chat_id
    
    def send_alert(self, message):
        # Send Telegram message
        pass
    
    def send_call_alert(self):
        # Trigger call via Telegram (if supported)
        pass
```

#### Step 3.3: Message Formatter
```python
# notifiers/formatter.py
def format_alert_message(account_id, alert_type, reason, email_link):
    return f"""
🚨 GOOGLE ADS ALERT 🚨

Type: {alert_type}
Account: {account_id}
Reason: {reason}

View Email: {email_link}

Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
```

### Phase 4: Main Monitor Loop (Week 3)

#### Step 4.1: Main Application
```python
# main.py
import time
from gmail_fetcher import GmailMonitor
from analyzer import MessageAnalyzer
from notifiers.whatsapp import WhatsAppNotifier
from notifiers.telegram import TelegramNotifier
from state_manager import StateManager

def main():
    # Initialize components
    gmail = GmailMonitor('credentials.json')
    analyzer = MessageAnalyzer()
    whatsapp = WhatsAppNotifier(...)
    telegram = TelegramNotifier(...)
    state = StateManager()
    
    print("Starting Gmail monitor...")
    
    while True:
        try:
            # Get last checked timestamp
            last_check = state.get_last_checked_timestamp()
            
            # Fetch new messages
            messages = gmail.get_new_messages(after_timestamp=last_check)
            
            for message in messages:
                # Parse message
                content = gmail.parse_message_content(message['id'])
                
                # Check if from Google Ads
                if not analyzer.is_google_ads_sender(content['from']):
                    continue
                
                # Detect suspension/stoppage
                if analyzer.detect_suspension(content['subject'], content['body']):
                    # Extract details
                    account_info = analyzer.extract_account_info(content['body'])
                    
                    # Format alert
                    alert_msg = format_alert_message(...)
                    
                    # Send notifications
                    whatsapp.send_alert(YOUR_NUMBER, alert_msg)
                    telegram.send_alert(alert_msg)
                    
                    # Log notification
                    state.log_notification(message['id'], 'suspension')
            
            # Update last checked timestamp
            state.update_last_checked_timestamp(time.time())
            
            # Wait before next check
            time.sleep(60)  # Check every 60 seconds
            
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(30)  # Wait before retry

if __name__ == "__main__":
    main()
```

### Phase 5: Deployment & Testing (Week 4)

#### Step 5.1: Configuration Management
- [ ] Create `config.yaml` for settings:
  ```yaml
  gmail:
    credentials_path: credentials.json
    check_interval: 60
  
  notifications:
    whatsapp:
      enabled: true
      to_number: "+1234567890"
    telegram:
      enabled: true
      chat_id: "123456789"
  
  keywords:
    - suspended
    - stopped
    - disabled
  ```

#### Step 5.2: Logging Setup
- [ ] Implement structured logging
- [ ] Set up log rotation
- [ ] Create error alerting

#### Step 5.3: Testing
- [ ] Unit tests for each module
- [ ] Integration tests
- [ ] Manual testing with test emails
- [ ] Load testing

#### Step 5.4: Deployment
- [ ] Choose hosting platform
- [ ] Set up systemd service (Linux) or equivalent
- [ ] Configure automatic restart on failure
- [ ] Set up monitoring dashboard

#### Step 5.5: Documentation
- [ ] Create README.md
- [ ] Document configuration options
- [ ] Write troubleshooting guide

---

## 5. Configuration Example

### Environment Variables
```bash
# .env file
GMAIL_CREDENTIALS_PATH=credentials.json
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
WHATSAPP_TO_NUMBER=whatsapp:+1234567890
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
CHECK_INTERVAL=60
```

---

## 6. Security Considerations

### 6.1 Credential Protection
- Store all credentials in environment variables or secret manager
- Never commit credentials to version control
- Use `.gitignore` for sensitive files

### 6.2 API Security
- Implement rate limiting
- Use exponential backoff for retries
- Validate all external inputs

### 6.3 Access Control
- Restrict file permissions (chmod 600 for sensitive files)
- Use principle of least privilege for API scopes

---

## 7. Monitoring & Maintenance

### 7.1 System Health Checks
- Log heartbeat every 5 minutes
- Send daily health report
- Alert if monitoring stops

### 7.2 Maintenance Tasks
- Rotate logs weekly
- Review and update keywords monthly
- Update dependencies quarterly

### 7.3 Metrics to Track
- Messages processed per day
- Alerts sent
- API errors
- System uptime

---

## 8. Future Enhancements

### Phase 2 Features
- [ ] Web dashboard for viewing alerts history
- [ ] Support for multiple Gmail accounts
- [ ] Custom keyword configuration via UI
- [ ] SMS fallback option
- [ ] Email digest of daily activity

### Phase 3 Features
- [ ] Machine learning for better detection
- [ ] Integration with Google Ads API for automated actions
- [ ] Mobile app for alert management
- [ ] Multi-user support with role-based access

---

## 9. Risks & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Gmail API rate limits | High | Medium | Implement caching, reduce polling frequency |
| False positives | Medium | High | Refine keyword matching, add manual review |
| Notification delivery failure | High | Low | Implement retry logic, multiple channels |
| Token expiration | Medium | Medium | Automatic token refresh, monitoring |

---

## 10. Success Metrics

- **Zero missed critical alerts**: 100% detection rate for suspension emails
- **Fast notification**: < 2 minutes from email arrival to notification
- **High uptime**: 99.5%+ system availability
- **Low false positives**: < 5% false alarm rate

---

## 11. Timeline Summary

- **Week 1**: Setup and authentication (all APIs)
- **Week 2**: Core monitoring logic and message analysis
- **Week 3**: Notification system and main loop
- **Week 4**: Testing, deployment, and documentation

**Total Duration**: 4 weeks for MVP

---

## 12. Resources Required

### Development
- 1 Python developer (4 weeks)

### Infrastructure
- Cloud VM or serverless function ($5-20/month)
- Twilio WhatsApp API ($0.005 per message)
- Domain (optional, for webhook endpoints)

### Third-party Services
- Google Cloud Platform (Gmail API - free tier)
- Twilio (WhatsApp)
- Telegram (free)

---

## Appendix A: Code Repository Structure

```
gmail-ads-monitor/
├── main.py
├── config.yaml
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── modules/
│   ├── __init__.py
│   ├── gmail_fetcher.py
│   ├── analyzer.py
│   └── state_manager.py
├── notifiers/
│   ├── __init__.py
│   ├── whatsapp.py
│   ├── telegram.py
│   └── formatter.py
├── tests/
│   ├── test_gmail_fetcher.py
│   ├── test_analyzer.py
│   └── test_notifiers.py
└── logs/
    └── .gitkeep
```

---

## Appendix B: Sample Alert Messages

### WhatsApp Alert
```
🚨 GOOGLE ADS ALERT 🚨

Type: Account Suspended
Account: 123-456-7890
Reason: Policy violation detected

Your Google Ads account has been suspended due to policy violations. Immediate action required.

View Email: https://mail.google.com/mail/u/0/#inbox/msg123

Time: 2025-12-18 14:30:22
```

### Telegram Alert
```
⚠️ URGENT: Google Ads Account Issue

Account 123-456-7890 has been STOPPED

Click to view details: [Link]

Detected: 2 minutes ago
```