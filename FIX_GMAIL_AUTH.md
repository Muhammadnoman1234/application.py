# How to Fix Gmail Authentication Issues

Based on the error messages you're seeing, there's an issue with the Gmail authentication. Here's a step-by-step guide to fix it:

## Step 1: Enable 2-Factor Authentication

1. Go to your Google Account settings: https://myaccount.google.com/
2. In the left navigation panel, select "Security"
3. Under "Signing in to Google," select "2-Step Verification"
4. Click "Get Started" and follow the prompts to set up 2FA

## Step 2: Generate an App Password

1. In the "Security" section of your Google Account, select "App passwords"
2. If you don't see this option, make sure 2-Step Verification is enabled
3. Select "Mail" as the app
4. Select "Windows Computer" as the device
5. Click "Generate"
6. Copy the 16-character app password (without spaces)

## Step 3: Update Your Application Password

1. Open `app.py` in your project
2. Find the line with:
   ```python
   app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD') or 'Noman12345678@'
   ```
3. Replace `'Noman12345678@'` with your generated app password
4. Save the file

## Step 4: Set Environment Variable (Recommended)

Instead of hardcoding the password, set it as an environment variable:

### Windows:
```cmd
set MAIL_PASSWORD=your_generated_16_character_app_password
```

### Mac/Linux:
```bash
export MAIL_PASSWORD=your_generated_16_character_app_password
```

## Step 5: Restart Your Application

1. Stop the current Flask application (Ctrl+C)
2. Start it again:
   ```bash
   python app.py
   ```

## Step 6: Test the Email Function

Run the test script:
```bash
python test_email_function.py
```

## Common Issues and Solutions

### Issue: "Username and Password not accepted"
**Solutions**:
1. Make sure you're using the App Password, not your regular Gmail password
2. Ensure there are no extra spaces in the password
3. Verify that 2-Factor Authentication is enabled

### Issue: "Application-specific password not configured"
**Solution**: You need to generate an App Password as described in Step 2 above

### Issue: Connection timeout or network errors
**Solutions**:
1. Check your internet connection
2. Verify that your firewall isn't blocking SMTP connections
3. Try using a different network

## Verification Steps

1. After making changes, restart your Flask application
2. Submit a test application through the admission form
3. Check if the application appears in your admin panel
4. Check if emails are being sent (they may go to spam)

## Alternative Solution: Use a Different Email Provider

If you continue to have issues with Gmail, you can use a different email provider:

1. Update the SMTP settings in `app.py`:
   ```python
   app.config['MAIL_SERVER'] = 'smtp.your-provider.com'
   app.config['MAIL_PORT'] = 587  # or the port your provider uses
   app.config['MAIL_USERNAME'] = 'your-email@your-provider.com'
   app.config['MAIL_PASSWORD'] = 'your-password'
   ```

## Still Having Issues?

If you're still experiencing problems:

1. Check the Flask console for detailed error messages
2. Verify that your Gmail account is not blocked for security reasons
3. Try accessing your Gmail account from a web browser to ensure it's working
4. Consider creating a new Gmail account specifically for this application

## Security Notes

- Never share your Gmail password or app password
- Use environment variables in production
- Regularly rotate your app passwords
- The current implementation is for development purposes only