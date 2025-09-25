"""
Diagnosis script to help troubleshoot email configuration issues
"""
import smtplib
import socket
import ssl
from email.mime.text import MIMEText

def check_internet_connection():
    """Check if we have internet connection"""
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except:
        return False

def check_smtp_server(server, port):
    """Check if SMTP server is reachable"""
    try:
        socket.create_connection((server, port), timeout=10)
        return True
    except Exception as e:
        print(f"Cannot connect to {server}:{port} - {e}")
        return False

def test_smtp_tls(server, port):
    """Test TLS connection to SMTP server"""
    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(server, port, timeout=10) as server:
            server.starttls(context=context)
            print(f"TLS connection to {server} successful")
            return True
    except Exception as e:
        print(f"TLS connection failed: {e}")
        return False

def main():
    print("=== Email Configuration Diagnosis ===\n")
    
    # Check internet connection
    print("1. Checking internet connection...")
    if check_internet_connection():
        print("   ✓ Internet connection: OK")
    else:
        print("   ✗ Internet connection: FAILED")
        print("   Please check your network connection")
        return
    
    # Check SMTP server reachability
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    
    print(f"\n2. Checking SMTP server ({smtp_server}:{smtp_port})...")
    if check_smtp_server(smtp_server, smtp_port):
        print(f"   ✓ SMTP server {smtp_server}:{smtp_port} is reachable")
    else:
        print(f"   ✗ SMTP server {smtp_server}:{smtp_port} is NOT reachable")
        print("   Check your firewall settings or network configuration")
        return
    
    # Test TLS connection
    print(f"\n3. Testing TLS connection to {smtp_server}...")
    if test_smtp_tls(smtp_server, smtp_port):
        print("   ✓ TLS connection successful")
    else:
        print("   ✗ TLS connection failed")
        return
    
    print("\n=== Diagnosis Complete ===")
    print("Your network configuration appears to be correct.")
    print("If you're still having email issues, please check:")
    print("1. Your Gmail credentials (username and app password)")
    print("2. That 2-Factor Authentication is enabled")
    print("3. That you've generated an App Password")
    print("4. Refer to EMAIL_SETUP.md for detailed instructions")

if __name__ == '__main__':
    main()