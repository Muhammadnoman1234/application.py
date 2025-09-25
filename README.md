# Code Wise Institute Web Application

This is a modern web application for Code Wise Institute, built with HTML, CSS, JavaScript, and Flask.

## Features

- Responsive design that works on all devices
- Modern UI with smooth animations
- Interactive course cards
- Contact form
- Admission form for new students with email functionality
- Admin panel for managing applications
- Smooth scrolling navigation

## Installation

1. Make sure you have Python installed
2. Install required packages: `pip install -r requirements.txt`
3. Configure email settings (see EMAIL_SETUP.md for instructions)
4. Run the application: `python app.py`

## Usage

After running the application, open your browser and navigate to:
- http://127.0.0.1:5000 (Home page)
- http://127.0.0.1:5000/admission (Admission form)
- http://127.0.0.1:5000/admin/login (Admin panel)

Admin Credentials:
- Username: codewiseinstitute178@gmail.com
- Password: Noman12345678@

## Project Structure

```
application/
├── app.py              # Flask application
├── test_email.py       # Email configuration test script
├── test_email_function.py # Email function test script
├── test_application.py # Application functionality test script
├── applications.json   # Stored application data (created automatically)
├── requirements.txt    # Project dependencies
├── EMAIL_SETUP.md      # Email configuration instructions
├── FIX_GMAIL_AUTH.md   # Guide to fix Gmail authentication issues
├── TROUBLESHOOTING.md  # Troubleshooting guide
├── ADMIN_GUIDE.md      # Admin panel guide
├── templates/
│   ├── index.html      # Main HTML file
│   ├── admission.html  # Admission form
│   ├── admin_login.html # Admin login page
│   └── admin_dashboard.html # Admin dashboard
├── static/
│   ├── styles.css      # CSS styling
│   └── script.js       # JavaScript functionality
├── README.md           # This file
└── architecture.md     # Application architecture
```

## Technologies Used

- HTML5
- CSS3
- JavaScript
- Flask (Python web framework)
- Flask-Mail (for email functionality)

## Troubleshooting

If you encounter issues with the admission form submission:
1. Check the Flask console for error messages
2. Verify your email configuration using EMAIL_SETUP.md
3. Run the test script: `python test_email.py`
4. Refer to TROUBLESHOOTING.md for common solutions
5. Follow FIX_GMAIL_AUTH.md to resolve Gmail authentication issues

## Author

Code Wise Institute