import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv(override=True)

def send_email(to_email, subject, body_html):
    """
    Sends an automated email using Gmail SMTP.
    Requires SENDER_EMAIL and SENDER_PASSWORD in the .env file.
    """
    sender_email = os.getenv('SENDER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')

    if not sender_email or not sender_password:
        print("WARNING: SENDER_EMAIL or SENDER_PASSWORD not configured. Email not sent.")
        print(f"Mock Email intended for {to_email}: {subject}")
        return False

    try:
        # Set up the MIME
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = to_email
        message['Subject'] = subject

        # Attach the HTML body
        message.attach(MIMEText(body_html, 'html'))

        # Remove spaces from App Password
        clean_password = sender_password.replace(" ", "")

        # Connect to Gmail SMTP server
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, clean_password)
            server.send_message(message)
            
        print(f"Successfully sent email to {to_email}")
        return True
    except Exception as e:
        print(f"Error sending email to {to_email}: {e}")
        return False
