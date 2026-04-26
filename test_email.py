import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

def test_email():
    sender_email = os.getenv('SENDER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')
    
    print(f"Using email: {sender_email}")
    print(f"Password length: {len(sender_password) if sender_password else 0}")
    
    try:
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = sender_email
        message['Subject'] = "Test Email"
        message.attach(MIMEText("This is a test email.", 'html'))
        
        # Remove spaces from app password as it's a common issue
        clean_password = sender_password.replace(" ", "")

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            # enable debug output
            server.set_debuglevel(1)
            server.login(sender_email, clean_password)
            server.send_message(message)
            
        print("Success!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_email()
