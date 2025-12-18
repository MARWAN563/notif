# Gmail Google Ads Account Monitor & Alert System

An automated monitoring system that continuously checks Gmail for Google Ads notifications, specifically detecting account suspension or stoppage messages, and sends immediate alerts via WhatsApp or Telegram.

## Features

-   **Gmail Monitoring**: Continuously polls Gmail for new messages from Google Ads.
-   **Message Analysis**: Detects keywords related to account suspensions or stoppages.
-   **Notification System**: Sends alerts via WhatsApp and/or Telegram with account details.
-   **State Management**: Tracks last checked timestamp and logs notifications to prevent duplicates.
-   **Configurable**: Easy to configure via `config.yaml` and environment variables.

## Table of Contents

1.  [Installation](#installation)
2.  [Configuration](#configuration)
    *   [Gmail API Setup](#gmail-api-setup)
    *   [Twilio WhatsApp Setup](#twilio-whatsapp-setup)
    *   [Telegram Bot Setup](#telegram-bot-setup)
    *   [.env File](#env-file)
    *   [config.yaml File](#configyaml-file)
3.  [Running the Application](#running-the-application)
4.  [Running Tests](#running-tests)
5.  [Project Structure](#project-structure)
6.  [Troubleshooting](#troubleshooting)

## 1. Installation

1.  **Clone the repository (if applicable):**
    ```bash
    git clone <repository-url>
    cd gmail-ads-monitor
    ```

2.  **Create a Python virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    *   **On Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    *   **On macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 2. Configuration

Before running the application, you need to set up credentials for Gmail, WhatsApp (via Twilio), and Telegram.

### Gmail API Setup

To enable the application to read your Gmail, you need to set up a Google Cloud Project and obtain `credentials.json`.

1.  **Go to the Google Cloud Console:** [console.cloud.google.com](https://console.cloud.google.com/)
2.  **Create a new project** or select an existing one.
3.  **Enable the Gmail API:**
    *   In the search bar, search for "Gmail API" and select it.
    *   Click "Enable".
4.  **Create OAuth 2.0 Client ID credentials:**
    *   Navigate to "APIs & Services" > "Credentials".
    *   Click "CREATE CREDENTIALS" > "OAuth client ID".
    *   Choose "Desktop app" as the application type.
    *   Give it a name (e.g., "Gmail Monitor Desktop App").
    *   Click "Create".
    *   **Download the `client_secret.json` file.** Rename this file to `credentials.json` and place it in the root directory of this project (`gmail-ads-monitor/`).
5.  **First Run Authorization:** The first time you run the script, a browser window will open asking you to authorize access to your Gmail account. After authorization, a `token.pickle` file will be created to store your credentials securely for future runs.

### Twilio WhatsApp Setup

To send WhatsApp notifications, you need a Twilio account and a WhatsApp-enabled phone number.

1.  **Create a Twilio Account:** [twilio.com](https://www.twilio.com/try-twilio)
2.  **Get a WhatsApp-enabled Twilio number:** Follow Twilio's guide to enable WhatsApp on a Twilio number or use the Twilio Sandbox for WhatsApp for testing.
3.  **Find your Account SID and Auth Token:** These can be found on your Twilio Console dashboard.
4.  **Update your `.env` file** (see below) with `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_WHATSAPP_FROM` (your Twilio WhatsApp number, e.g., `whatsapp:+14155238886`).
5.  **Important:** Ensure you have accepted the Twilio WhatsApp Business API Terms of Service.

### Telegram Bot Setup

To send Telegram notifications, you need to create a Telegram Bot.

1.  **Open Telegram and search for `@BotFather`**.
2.  **Start a chat with `@BotFather`** and send `/newbot`.
3.  **Follow the instructions** to choose a name and a username for your bot.
4.  **`@BotFather` will give you an API token.** Copy this token.
5.  **Find your Chat ID:**
    *   Start a conversation with your newly created bot.
    *   Forward any message from your bot to `@userinfobot`.
    *   `@userinfobot` will reply with your Chat ID.
6.  **Update your `.env` file** (see below) with `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.

### .env File

Create a file named `.env` in the root directory of the project, next to `.env.example`. Populate it with your sensitive credentials and configuration.

```ini
# .env
GMAIL_CREDENTIALS_PATH=credentials.json
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886 # Your Twilio WhatsApp number
WHATSAPP_TO_NUMBER=+1234567890 # The number to receive WhatsApp alerts (E.164 format)
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
TELEGRAM_CHAT_ID=YOUR_TELEGRAM_CHAT_ID
CHECK_INTERVAL=60 # Interval in seconds to check for new emails (default: 60)
```

### config.yaml File

The `config.yaml` file contains general settings for the application. You can modify it to suit your needs.

```yaml
gmail:
  credentials_path: credentials.json
  check_interval: 60

notifications:
  whatsapp:
    enabled: true
    to_number: "+1234567890" # Default, can be overridden by WHATSAPP_TO_NUMBER in .env
  telegram:
    enabled: true
    chat_id: "123456789" # Default, can be overridden by TELEGRAM_CHAT_ID in .env

keywords:
  - suspended
  - suspension
  - stopped
  - disabled
  - policy violation
  - account closed
```
**Note:** Values in `.env` will override values in `config.yaml` for shared settings like `CHECK_INTERVAL`, `WHATSAPP_TO_NUMBER`, and `TELEGRAM_CHAT_ID`.

## 3. Running the Application

1.  **Activate your virtual environment** (if not already active).
2.  **Run the main script:**
    ```bash
    python main.py
    ```
    The application will start monitoring your Gmail inbox for Google Ads alerts. Logs will be printed to the console.

## 4. Running Tests

To run the unit tests:

1.  **Activate your virtual environment**.
2.  **Navigate to the `tests` directory**:
    ```bash
    cd tests
    ```
3.  **Run the tests**:
    ```bash
    python -m unittest discover
    ```
    Alternatively, you can run individual test files:
    ```bash
    python test_state_manager.py
    python test_analyzer.py
    python test_notifiers.py
    ```

## 5. Project Structure

```
gmail-ads-monitor/
├── main.py                     # Main application entry point
├── config.yaml                 # Configuration settings
├── requirements.txt            # Python dependencies
├── .env.example                # Example environment variables
├── .gitignore                  # Files to ignore in Git
├── README.md                   # Project documentation
├── modules/
│   ├── __init__.py
│   ├── gmail_fetcher.py        # Handles Gmail API interaction
│   ├── analyzer.py             # Analyzes email content for keywords
│   └── state_manager.py        # Manages application state (last checked timestamp, notifications)
├── notifiers/
│   ├── __init__.py
│   ├── whatsapp.py             # Handles WhatsApp notifications via Twilio
│   ├── telegram.py             # Handles Telegram notifications via Telegram Bot API
│   └── formatter.py            # Formats alert messages
├── tests/
│   ├── test_gmail_fetcher.py   # Unit tests for GmailFetcher (mocked)
│   ├── test_analyzer.py        # Unit tests for MessageAnalyzer
│   ├── test_notifiers.py       # Unit tests for Notifiers (formatter)
└── logs/
    └── .gitkeep                # Ensures 'logs' directory is tracked by Git
```

## 6. Troubleshooting

*   **Gmail API Authorization Error**: Ensure `credentials.json` is correctly placed and you have authorized the app through the browser. Delete `token.pickle` to force re-authorization.
*   **Twilio Errors**: Double-check your `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_WHATSAPP_FROM`, and `WHATSAPP_TO_NUMBER` in your `.env` file. Ensure your Twilio number is WhatsApp-enabled.
*   **Telegram Errors**: Verify `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in your `.env` file. Ensure your bot is started and you have sent it a message.
*   **Missing Dependencies**: Run `pip install -r requirements.txt`.
*   **Configuration Overrides**: Remember that environment variables in `.env` take precedence over settings in `config.yaml`.
*   **Log Files**: Check the console output for error messages. More advanced logging can be configured in `main.py`.