# Email Setup Instructions

To enable the email functionality for the admission form, you need to configure Gmail SMTP settings properly.

## Gmail Configuration Steps

### Step 1: Enable 2-Factor Authentication
1. Go to your Google Account settings (https://myaccount.google.com/)
2. In the left navigation panel, select "Security"
3. Under "Signing in to Google," select "2-Step Verification"
4. Click "Get Started" and follow the prompts to set up 2FA

### Step 2: Generate App Password
1. In the "Security" section of your Google Account, select "App passwords"
2. If you don't see this option, make sure 2-Step Verification is enabled
3. Select "Mail" as the app
4. Select "Windows Computer" (or other) as the device
5. Click "Generate"
6. Copy the 16-character app password (without spaces)

### Step 3: Update Application Configuration
1. Open `app.py`
2. Replace `'Noman12345678@'` with your generated app password
3. Save the file

## Testing the Email Configuration

Run the test script to verify your email setup:

```bash
python test_email.py
```

## Common Issues and Solutions

### Issue: "Username and Password not accepted"
**Solutions**:
1. Double-check that you're using the App Password, not your regular Gmail password
2. Ensure there are no extra spaces in the password
3. Verify that 2-Factor Authentication is enabled

### Issue: "Application-specific password not configured"
**Solution**: You need to generate an App Password as described in Step 2 above

### Issue: Connection timeout or network errors
**Solutions**:
1. Check your internet connection
2. Verify that your firewall isn't blocking SMTP connections
3. Try using a different network

## Environment Variables (Recommended for Security)

Instead of hardcoding credentials, use environment variables:

Windows:
```cmd
set MAIL_PASSWORD=your_generated_app_password
```

Mac/Linux:
```bash
export MAIL_PASSWORD=your_generated_app_password
```

Then restart your Flask application.

## Security Notes

- Never commit the actual app password to version control
- Store sensitive credentials in environment variables in production
- Regularly rotate your app passwords
- The current implementation is for development purposes only

## Alternative: Using Environment Variables

To use environment variables:
1. Set the MAIL_PASSWORD environment variable as shown above
2. The application will automatically use it instead of the hardcoded password