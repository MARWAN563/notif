# Steps to Run the Project

This guide provides the essential steps to get the Gmail Google Ads Account Monitor & Alert System up and running.

## 1. Prerequisites

*   Python 3.9+ installed.
*   A Google account (to monitor with Gmail).
*   A second Google account (to send email notifications). This is recommended for security.
*   A Telegram account (optional, for Telegram notifications).

## 2. Installation

1.  **Clone the Repository:**
    If you have git installed, clone the repository. Otherwise, download the source code as a ZIP file and extract it.

2.  **Create and Activate a Virtual Environment:**
    Open a terminal or command prompt in the project directory and run:

    ```bash
    # Create the virtual environment
    python -m venv venv

    # Activate it
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 3. Configuration

### Step 3.1: Set up Gmail API for Reading Emails

You need to authorize the application to read your Gmail inbox.

1.  **Go to the Google Cloud Console:** [console.cloud.google.com](https://console.cloud.google.com/)
2.  **Create a new project.**
3.  **Enable the Gmail API.**
4.  **Create OAuth 2.0 Credentials:**
    *   Go to "APIs & Services" > "Credentials".
    *   Click "CREATE CREDENTIALS" > "OAuth client ID".
    *   Select "Desktop app" as the application type.
    *   Click "Create".
    *   **Download the `client_secret.json` file, rename it to `credentials.json`, and place it in the project's root directory.**

### Step 3.2: Set up Gmail for Sending Email Alerts

For sending email notifications, you'll need to use a Gmail account (preferably a different one than the one you are monitoring) and generate an "App Password".

1.  **Enable 2-Step Verification** for your Gmail account.
2.  **Generate an App Password:**
    *   Go to your Google Account settings: [myaccount.google.com/security](https://myaccount.google.com/security)
    *   Under "Signing in to Google", click on "App passwords".
    *   Select "Mail" for the app and "Other (Custom name)" for the device. Give it a name like "Gmail Ads Monitor".
    *   Google will generate a 16-character password. **Copy this password.** You will need it for the `.env` file.

### Step 3.3: Set up the `.env` File

Create a file named `.env` in the root directory. Copy the contents of `.env.example` into it and fill in the values.

```ini
# .env file

# --- Gmail API for Reading Emails ---
GMAIL_CREDENTIALS_PATH=credentials.json

# --- SMTP for Sending Email Alerts ---
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_sending_gmail@gmail.com
SMTP_PASSWORD=your_16_character_app_password
EMAIL_TO=recipient_email@example.com # Where you want to receive alerts

# --- Telegram (Optional) ---
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# --- General Settings ---
CHECK_INTERVAL=60 # How often to check for emails in seconds
```

## 4. Running the Application

1.  **First Run (Gmail Authorization):**
    The first time you run the app, a browser window will open. You will need to log in to the Gmail account you want to **monitor** and grant the application permission to read your emails. After you approve, a `token.pickle` file will be created in the project directory.

2.  **Start the Monitor:**
    Run the `main.py` script from your terminal:

    ```bash
    python main.py
    ```

The application is now running. It will check for new Google Ads emails at the interval you specified and send email/Telegram alerts if it finds any suspension notices.
