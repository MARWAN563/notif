# Gmail Google Ads Account Monitor & Alert System

An automated monitoring system that continuously checks Gmail for Google Ads notifications, specifically detecting account suspension or stoppage messages, and sends immediate alerts via WhatsApp or Telegram.

## Features

-   **Gmail Monitoring**: Continuously polls Gmail for new messages from Google Ads.
-   **Message Analysis**: Detects keywords related to account suspensions or stoppages.
-   **Notification System**: Sends alerts via Email and/or Telegram with account details.
-   **State Management**: Tracks last checked timestamp and logs notifications to prevent duplicates.
-   **Configurable**: Easy to configure via `config.yaml` and environment variables.

## Table of Contents

1.  [Installation](#installation)
2.  [Configuration](#configuration)
    *   [Gmail API Setup (for reading emails)](#gmail-api-setup-for-reading-emails)
    *   [Email Notifier Setup (for sending alerts)](#email-notifier-setup-for-sending-alerts)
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

Before running the application, you need to set up credentials for Gmail (for both reading and sending), and Telegram.

### Gmail API Setup (for reading emails)

To enable the application to read your Gmail, you need to set up a Google Cloud Project and obtain `credentials.json`.

For detailed instructions, please see the `steps.md` file. A `credentials.json.example` file is also provided to show the expected structure.

### Email Notifier Setup (for sending alerts)

For sending email notifications, you'll need to use a Gmail account (preferably a different one than the one you are monitoring) and generate an "App Password".

1.  **Enable 2-Step Verification** for the Gmail account you want to send alerts from.
2.  **Generate an App Password:**
    *   Go to your Google Account settings: [myaccount.google.com/security](https://myaccount.google.com/security)
    *   Under "Signing in to Google", click on "App passwords".
    *   Select "Mail" for the app and "Other (Custom name)" for the device. Give it a name like "Gmail Ads Monitor".
    *   Google will generate a 16-character password. **Copy this password.** You will need it for the `.env` file.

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
# --- Gmail API for Reading Emails ---
GMAIL_CREDENTIALS_PATH=credentials.json

# --- SMTP for Sending Email Alerts ---
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_sending_gmail@gmail.com
SMTP_PASSWORD=your_16_character_app_password
EMAIL_TO=recipient_email@example.com # Where you want to receive alerts

# --- Telegram (Optional) ---
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
TELEGRAM_CHAT_ID=YOUR_TELEGRAM_CHAT_ID

# --- General Settings ---
CHECK_INTERVAL=60 # Interval in seconds to check for new emails (default: 60)
```

### config.yaml File

The `config.yaml` file contains general settings for the application. You can modify it to suit your needs.

```yaml
gmail:
  credentials_path: credentials.json
  check_interval: 60

notifications:
  email:
    enabled: true
    to_email: "your_email@example.com"
    smtp_server: "smtp.gmail.com"
    smtp_port: 587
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
**Note:** Values in `.env` will override values in `config.yaml` for shared settings.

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
├── steps.md                    # Detailed steps to get credentials.json
├── credentials.json.example    # Example of credentials.json
├── modules/
│   ├── __init__.py
│   ├── gmail_fetcher.py        # Handles Gmail API interaction
│   ├── analyzer.py             # Analyzes email content for keywords
│   └── state_manager.py        # Manages application state (last checked timestamp, notifications)
├── notifiers/
│   ├── __init__.py
│   ├── email.py                # Handles Email notifications
│   ├── telegram.py             # Handles Telegram notifications via Telegram Bot API
│   └── formatter.py            # Formats alert messages
├── tests/
│   ├── test_gmail_fetcher.py   # Unit tests for GmailFetcher (mocked)
│   ├── test_analyzer.py        # Unit tests for MessageAnalyzer
│   └── test_notifiers.py       # Unit tests for Notifiers (formatter)
└── logs/
    └── .gitkeep                # Ensures 'logs' directory is tracked by Git
```

## 6. Troubleshooting

*   **Gmail API Authorization Error**: Ensure `credentials.json` is correctly placed and you have authorized the app through the browser. Delete `token.pickle` to force re-authorization.
*   **Email Sending Errors**:
    *   Ensure you have generated and are using an "App Password" for `SMTP_PASSWORD` in your `.env` file, not your regular Gmail password.
    *   Double-check your `SMTP_EMAIL` and `EMAIL_TO` addresses.
*   **Telegram Errors**: Verify `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in your `.env` file. Ensure your bot is started and you have sent it a message.
*   **Missing Dependencies**: Run `pip install -r requirements.txt`.
*   **Configuration Overrides**: Remember that environment variables in `.env` take precedence over settings in `config.yaml`.
*   **Log Files**: Check the console output for error messages. More advanced logging can be configured in `main.py`.