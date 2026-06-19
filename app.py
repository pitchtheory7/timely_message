import os
import smtplib
from email.message import EmailMessage
from datetime import datetime
import pytz

def send_email():
    # 1. Get the current time dynamically in Indian Standard Time (IST)
    ist_timezone = pytz.timezone('Asia/Kolkata')
    now_ist = datetime.now(ist_timezone)
    
    # Format time nicely, e.g., "05:00 AM" or "02:00 PM"
    current_time_str = now_ist.strftime("%I:%00 %p") 

    # 2. Build your 5-sentence dynamic message body
    body = (
        f"Hi, it's {current_time_str} o'clock.\n"
        "Hope your day is going incredibly well so far.\n"
        "This is an automated checkpoint to keep you updated on your routine.\n"
        "Make sure to take a short break, stretch, and stay hydrated right now.\n"
        "Have a wonderful rest of your day ahead!"
    )

    # 3. Setup email structures
    msg = EmailMessage()
    msg['Subject'] = f"Scheduled Alert: {current_time_str}"
    msg['From'] = os.environ.get("SENDER_EMAIL")
    msg['To'] = os.environ.get("RECEIVER_EMAIL")
    msg.set_content(body)

    # 4. Send the email via Gmail SMTP
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(os.environ.get("SENDER_EMAIL"), os.environ.get("EMAIL_PASSWORD"))
            smtp.send_message(msg)
        print(f"Successfully sent the {current_time_str} email!")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    send_email()
