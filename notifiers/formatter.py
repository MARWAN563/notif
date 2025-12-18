from datetime import datetime

def format_alert_message(account_id, alert_type, reason, email_link, timestamp):
    # Convert Unix timestamp to a readable datetime string
    dt_object = datetime.fromtimestamp(timestamp)
    formatted_time = dt_object.strftime('%Y-%m-%d %H:%M:%S')

    return f"""
🚨 GOOGLE ADS ALERT 🚨

Type: {alert_type}
Account: {account_id if account_id else 'N/A'}
Reason: {reason if reason else 'Not specified'}

View Email: {email_link}

Time: {formatted_time}
"""
