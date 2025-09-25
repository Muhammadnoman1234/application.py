"""
Test the email function directly
"""
import os
import sys

# Add the current directory to the path so we can import app
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the email function from our app
from app import app, send_email_with_fallback

def test_email_function():
    print("Testing email function...")
    
    with app.app_context():
        # Test sending a simple email
        success = send_email_with_fallback(
            subject="Test Email from Code Wise Institute",
            body="This is a test email to verify the email function is working correctly.",
            recipients=['codewiseinstitute178@gmail.com']
        )
        
        if success:
            print("✓ Email function is working correctly!")
            return True
        else:
            print("✗ Email function failed")
            return False

if __name__ == '__main__':
    test_email_function()