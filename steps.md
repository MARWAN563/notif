# Detailed Steps to Obtain `credentials.json`

This guide provides a step-by-step walkthrough for creating the `credentials.json` file required to run the Gmail Ads Monitor application. This file authorizes the application to securely read emails from your Gmail account on your behalf.

## Before You Begin

*   You need a Google account (e.g., your personal Gmail or a Google Workspace account).
*   The process involves creating a project in the Google Cloud Console. This is free and is only used to manage access to Google APIs.

---

## Step 1: Go to the Google Cloud Console

1.  Open your web browser and navigate to the [Google Cloud Console](https://console.cloud.google.com/).
2.  If you are not already logged in, sign in with your Google account.

## Step 2: Create a New Google Cloud Project

1.  At the top of the page, next to the "Google Cloud Platform" logo, you will see a project dropdown menu. Click on it.
2.  In the dialog that appears, click the **"NEW PROJECT"** button.
3.  Give your project a name, for example, "Gmail Ads Alerting System".
4.  An "Organization" is optional. You can leave it as "No organization".
5.  Click the **"CREATE"** button.

## Step 3: Enable the Gmail API for Your Project

1.  Once your project is created, make sure it is selected in the project dropdown at the top of the page.
2.  In the search bar at the top of the console, type **"Gmail API"** and press Enter.
3.  Click on "Gmail API" from the search results.
4.  On the Gmail API page, click the **"ENABLE"** button.

## Step 4: Configure the OAuth Consent Screen

Before you can create credentials, Google requires you to set up a "consent screen". This is the screen that will be shown to you the first time you run the application, asking for permission to access your data.

1.  From the menu on the left, navigate to **"APIs & Services" > "OAuth consent screen"**.
2.  You will be asked to choose a "User Type". Select **"External"** and click **"CREATE"**.
3.  On the next page ("Edit app registration"), you will need to fill in some basic information:
    *   **App name:** Give your app a name, e.g., "Gmail Monitor".
    *   **User support email:** Select your email address from the dropdown.
    *   **App logo:** You can leave this blank.
    *   **Developer contact information:** Enter your email address again.
4.  Click **"SAVE AND CONTINUE"**.
5.  On the "Scopes" page, you can skip this for now. Click **"SAVE AND CONTINUE"**.
6.  On the "Test users" page:
    *   Click the **"+ ADD USERS"** button.
    *   Enter the email address of the Gmail account you want to **monitor**. This is a critical step.
    *   Click **"ADD"**.
7.  Click **"SAVE AND CONTINUE"**.
8.  You will see a summary page. Click **"BACK TO DASHBOARD"**.

## Step 5: Create the OAuth 2.0 Credentials

Now you are ready to create the actual credentials file.

1.  From the menu on the left, navigate to **"APIs & Services" > "Credentials"**.
2.  At the top of the page, click **"+ CREATE CREDENTIALS"**.
3.  From the dropdown menu, select **"OAuth client ID"**.
4.  On the "Create OAuth client ID" page:
    *   For "Application type", select **"Desktop app"** from the dropdown menu.
    *   You can leave the "Name" as the default or change it to something like "Gmail Monitor Desktop Client".
5.  Click the **"CREATE"** button.
6.  A dialog box will appear titled "OAuth client created". It will show you your "Client ID" and "Client Secret". You don't need to copy these now.
7.  Click the **"DOWNLOAD JSON"** button on the right. This will download a file to your computer.

## Step 6: Rename and Place the File

1.  The file you downloaded will have a name like `client_secret_[...].json`.
2.  **Rename this file to `credentials.json`**.
3.  **Place this `credentials.json` file in the root directory of the project**, in the same folder as the `main.py` file.

---

## What Does `credentials.json` Look Like?

The file you downloaded is a JSON file containing the authentication information for your application. It should look similar to the example in `credentials.json.example`. The application will read this file to initiate the authorization process with Google.

**Never share your `credentials.json` file or commit it to version control.** It contains sensitive information that could allow access to your account.
