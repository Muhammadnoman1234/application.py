"""
Test script to verify email configuration
"""
import smtplib
from email.mime.text import MIMEText
import os

def test_email():
    # Email configuration
    smtp_server = 'smtp.gmail.com'
    smtp_port = 587
    username = 'codewiseinstitute178@gmail.com'
    password = os.environ.get('MAIL_PASSWORD') or 'Noman12345678@'
    
    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Enable TLS encryption
        server.login(username, password)
        server.quit()
        print("Email configuration is working correctly!")
        return True
    except Exception as e:
        print(f"Error with email configuration: {e}")
        print("\nTroubleshooting steps:")
        print("1. Check that your Gmail credentials are correct")
        print("2. Ensure 2-Factor Authentication is enabled")
        print("3. Generate an App Password if you haven't already")
        print("4. Make sure the App Password is correctly entered")
        return False

if __name__ == '__main__':
    print("Testing email configuration...")
    success = test_email()
    if not success:
        print("\nPlease check the EMAIL_SETUP.md file for detailed instructions.")