# Troubleshooting Guide

This guide will help you resolve common issues with the admission form and email functionality.

## Common Issues and Solutions

### 1. "There was an error submitting your application" Error

**Cause**: This error typically occurs due to email configuration issues.

**Solutions**:
1. **Check your app password**:
   - Ensure you've generated a Gmail app password
   - Verify the password is correctly entered in [app.py](file:///C:/Users/mn244/Desktop/application/app.py)
   - Make sure there are no extra spaces in the password

2. **Verify Gmail settings**:
   - Ensure 2-Factor Authentication is enabled on your Gmail account
   - Confirm that "Less secure app access" is not required (it's deprecated)

3. **Check network connectivity**:
   - Ensure your internet connection is stable
   - Verify that your firewall isn't blocking SMTP connections

### 2. "Username and Password not accepted" Error (Your Specific Error)

This is the exact error you encountered based on the logs:
```
(535, b'5.7.8 Username and Password not accepted. For more information, go to
5.7.8  https://support.google.com/mail/?p=BadCredentials')
```

**Solutions**:
1. **Generate a new App Password**:
   - Go to your Google Account settings
   - Navigate to Security > App passwords
   - Generate a new app password for "Mail" on "Windows Computer"
   - Replace the password in [app.py](file:///C:/Users/mn244/Desktop/application/app.py) with the new one

2. **Check for extra spaces**:
   - Make sure there are no leading or trailing spaces in the password
   - The password should be exactly 16 characters without spaces

3. **Verify the username**:
   - Ensure the username is exactly 'codewiseinstitute178@gmail.com'

### 3. Emails Not Being Received

**Solutions**:
1. **Check spam/junk folder**:
   - Emails might be filtered as spam
   - Add codewiseinstitute178@gmail.com to your contacts

2. **Verify recipient email**:
   - Ensure the email address in [app.py](file:///C:/Users/mn244/Desktop/application/app.py) is correct
   - Check that the Gmail account is active

### 4. Testing Email Configuration

Run the test script to verify your email setup:

```bash
python test_email.py
```

For detailed diagnosis of network issues:
```bash
python diagnose_email.py
```

### 5. Using Environment Variables (Recommended)

For better security, use environment variables instead of hardcoding credentials:

Windows:
```cmd
set MAIL_PASSWORD=your_generated_app_password
```

Mac/Linux:
```bash
export MAIL_PASSWORD=your_generated_app_password
```

Then restart your Flask application.

### 6. Debugging Steps

1. **Check the Flask console**:
   - Look for error messages when submitting the form
   - Pay attention to any SMTP-related errors

2. **Verify form data**:
   - Ensure all required fields are filled
   - Check browser console for JavaScript errors

3. **Test with a simple form**:
   - Create a minimal HTML form to isolate the issue

## Contact for Help

If you continue to experience issues, please provide:
1. The exact error message you're seeing
2. The Flask console output
3. Your email configuration (without the actual password)

## Security Notes

- Never share your Gmail password or app password
- Use environment variables in production
- Regularly rotate your app passwords