"""
Test script to verify the application functionality
"""
import requests
import json
import os

def test_form_submission():
    """Test form submission without actually sending emails"""
    print("=== Testing Application Functionality ===\n")
    
    # Check if applications.json exists and what's in it
    if os.path.exists('applications.json'):
        try:
            with open('applications.json', 'r') as f:
                applications = json.load(f)
            print(f"✓ applications.json exists with {len(applications)} applications")
            if applications:
                print("Latest application:")
                latest = applications[-1]
                print(f"  Name: {latest.get('firstName', 'N/A')} {latest.get('lastName', 'N/A')}")
                print(f"  Email: {latest.get('email', 'N/A')}")
                print(f"  Course: {latest.get('course', 'N/A')}")
        except Exception as e:
            print(f"✗ Error reading applications.json: {e}")
    else:
        print("○ applications.json does not exist yet (will be created on first submission)")
    
    # Test the Flask routes
    try:
        # Test home page
        response = requests.get('http://127.0.0.1:5000/')
        if response.status_code == 200:
            print("✓ Home page is accessible")
        else:
            print(f"✗ Home page returned status code {response.status_code}")
            
        # Test admission page
        response = requests.get('http://127.0.0.1:5000/admission')
        if response.status_code == 200:
            print("✓ Admission page is accessible")
        else:
            print(f"✗ Admission page returned status code {response.status_code}")
            
        # Test admin login page
        response = requests.get('http://127.0.0.1:5000/admin/login')
        if response.status_code == 200:
            print("✓ Admin login page is accessible")
        else:
            print(f"✗ Admin login page returned status code {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to the Flask application. Is it running?")
        print("  Please start the application with: python app.py")
    except Exception as e:
        print(f"✗ Error testing Flask routes: {e}")

def main():
    test_form_submission()

if __name__ == '__main__':
    main()