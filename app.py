from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_mail import Mail, Message
import logging
import os
import json
from datetime import datetime
from functools import wraps
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for sessions and flash messages

# Configuration for email sending
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'codewiseinstitute178@gmail.com'
# For security, we'll try to get the password from environment variable first
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD') or 'Noman12345678@'
app.config['MAIL_DEFAULT_SENDER'] = 'codewiseinstitute178@gmail.com'

# Try to initialize Flask-Mail, but handle potential errors
try:
    mail = Mail(app)
    mail_available = True
    logger.info("Flask-Mail initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Flask-Mail: {e}")
    mail_available = False

# Admin credentials (in production, these should be stored securely)
ADMIN_USERNAME = 'codewiseinstitute178@gmail.com'
ADMIN_PASSWORD = 'Noman12345678@'

# File to store applications
APPLICATIONS_FILE = 'applications.json'

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# Helper function to save application data
def save_application_data(data):
    try:
        # Read existing data
        if os.path.exists(APPLICATIONS_FILE):
            with open(APPLICATIONS_FILE, 'r') as f:
                applications = json.load(f)
        else:
            applications = []
        
        # Add timestamp
        data['timestamp'] = datetime.now().isoformat()
        
        # Add new application
        applications.append(data)
        
        # Save back to file
        with open(APPLICATIONS_FILE, 'w') as f:
            json.dump(applications, f, indent=2)
            
        logger.info(f"Application saved for {data.get('firstName', 'Unknown')} {data.get('lastName', 'Unknown')}")
        return True
    except Exception as e:
        logger.error(f"Error saving application data: {e}")
        return False

# Helper function to load application data
def load_application_data():
    try:
        if os.path.exists(APPLICATIONS_FILE):
            with open(APPLICATIONS_FILE, 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        logger.error(f"Error loading application data: {e}")
        return []

# Alternative email function using smtplib (fallback if Flask-Mail fails)
def send_email_smtp(subject, body, recipients):
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = app.config['MAIL_USERNAME']
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        
        # Add body to email
        msg.attach(MIMEText(body, 'plain'))
        
        # Create SMTP session
        server = smtplib.SMTP(app.config['MAIL_SERVER'], app.config['MAIL_PORT'])
        server.starttls()  # Enable TLS encryption
        server.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
        
        # Send email
        text = msg.as_string()
        server.sendmail(app.config['MAIL_USERNAME'], recipients, text)
        server.quit()
        
        logger.info(f"Email sent successfully via SMTP to {recipients}")
        return True
    except smtplib.SMTPAuthenticationError as e:
        logger.error(f"SMTP Authentication Error: {e}")
        return False
    except Exception as e:
        logger.error(f"Error sending email via SMTP: {e}")
        return False

# Function to send email with fallback options
def send_email_with_fallback(subject, body, recipients):
    # Try Flask-Mail first
    if mail_available:
        try:
            msg = Message(
                subject=subject,
                recipients=recipients,
                body=body
            )
            mail.send(msg)
            logger.info(f"Email sent successfully via Flask-Mail to {recipients}")
            return True
        except smtplib.SMTPAuthenticationError as e:
            logger.error(f"Flask-Mail SMTP Authentication Error: {e}")
            # Fall back to smtplib
            return send_email_smtp(subject, body, recipients)
        except Exception as e:
            logger.error(f"Flask-Mail failed: {e}")
            # Fall back to smtplib
            return send_email_smtp(subject, body, recipients)
    else:
        # Use smtplib as fallback
        return send_email_smtp(subject, body, recipients)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admission')
def admission():
    return render_template('admission.html')

@app.route('/submit_admission', methods=['POST'])
def submit_admission():
    try:
        # Get form data
        first_name = request.form.get('firstName')
        last_name = request.form.get('lastName')
        email = request.form.get('email')
        phone = request.form.get('phone')
        dob = request.form.get('dob')
        gender = request.form.get('gender')
        address = request.form.get('address')
        city = request.form.get('city')
        zip_code = request.form.get('zipCode')
        course = request.form.get('course')
        education = request.form.get('education')
        experience = request.form.get('experience')
        goals = request.form.get('goals')
        referral = request.form.get('referral')
        
        # Log received data
        logger.debug(f"Received form data: {first_name}, {last_name}, {email}")
        
        # Validate required fields
        if not all([first_name, last_name, email, phone]):
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('admission'))
        
        # Additional validation for date format
        if dob:
            try:
                # Validate date format
                datetime.strptime(dob, '%Y-%m-%d')
            except ValueError:
                flash('Invalid date format. Please use YYYY-MM-DD format for date of birth.', 'error')
                return redirect(url_for('admission'))
        
        # Prepare data for storage with proper None handling
        application_data = {
            'firstName': first_name.strip() if first_name else '',
            'lastName': last_name.strip() if last_name else '',
            'email': email.strip() if email else '',
            'phone': phone.strip() if phone else '',
            'dob': dob,
            'gender': gender,
            'address': address,
            'city': city,
            'zipCode': zip_code,
            'course': course,
            'education': education,
            'experience': experience,
            'goals': goals,
            'referral': referral
        }
        
        # Save application data
        if not save_application_data(application_data):
            flash('Error saving application data.', 'error')
            return redirect(url_for('admission'))
        
        # Create email content
        subject = f"New Admission Application from {first_name} {last_name}"
        
        # Map course codes to full names for better readability
        course_names = {
            'python': 'Python Programming',
            'web-dev': 'Web Development',
            'data-science': 'Data Science',
            'mobile-app': 'Mobile App Development',
            'ai-ml': 'AI & Machine Learning',
            'freelancing': 'Freelancing',
            'trading': 'Trading',
            'digital-marketing': 'Digital Marketing',
            'ai-chatgpt': 'AI & ChatGPT Training',
            'graphic-design': 'Graphic Design'
        }
        
        course_full_name = course_names.get(course, course) if course else 'Not specified'
        
        body = f"""
        New Admission Application Received:
        
        Personal Information:
        Name: {first_name} {last_name}
        Email: {email}
        Phone: {phone}
        Date of Birth: {dob}
        Gender: {gender}
        
        Address:
        {address}
        {city}, {zip_code}
        
        Course Interested In: {course_full_name}
        Highest Education Level: {education}
        Programming Experience: {experience}
        
        Career Goals:
        {goals}
        
        How they heard about us: {referral}
        """
        
        # Send email to the institute
        email_sent = send_email_with_fallback(
            subject=subject,
            body=body,
            recipients=['codewiseinstitute178@gmail.com']
        )
        
        # Send confirmation email to the applicant
        confirmation_sent = False
        if email:
            confirmation_body = f"""
            Dear {first_name} {last_name},
            
            Thank you for submitting your admission application to Code Wise Institute.
            We have received your application for the {course} course and will review it shortly.
            
            Our team will contact you with further details within 24-48 hours.
            
            Best regards,
            Code Wise Institute Admissions Team
            """
            
            confirmation_sent = send_email_with_fallback(
                subject="Thank you for your application to Code Wise Institute",
                body=confirmation_body,
                recipients=[email]
            )
        
        # Provide appropriate feedback to user
        if email_sent and confirmation_sent:
            logger.info(f"Both emails sent successfully for {first_name} {last_name}")
        elif email_sent:
            logger.warning(f"Notification email sent but confirmation email failed for {first_name} {last_name}")
        elif confirmation_sent:
            logger.warning(f"Confirmation email sent but notification email failed for {first_name} {last_name}")
        else:
            logger.warning(f"Both emails failed for {first_name} {last_name}, but application was saved")
            flash('Application submitted successfully! However, we encountered an issue sending confirmation emails. Your information has been saved and will be processed.', 'warning')
            return redirect(url_for('admission_success'))
        
        return redirect(url_for('admission_success'))
        
    except Exception as e:
        logger.error(f"Error submitting application: {str(e)}")
        flash(f'Error submitting application: {str(e)}. Please try again later.', 'error')
        return redirect(url_for('admission'))

@app.route('/admission_success')
def admission_success():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Application Submitted</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px;
                background-color: #f0f8ff;
            }
            .container {
                max-width: 600px;
                margin: 0 auto;
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 20px rgba(0,0,0,0.1);
            }
            h1 {
                color: #2c3e50;
            }
            .success {
                color: #27ae60;
            }
            .warning {
                color: #f39c12;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1 class="success">Application Submitted Successfully!</h1>
            <p>Thank you for applying to Code Wise Institute.</p>
            <p>We have received your application and will review it shortly.</p>
            <p>Our team will contact you with further details within 24-48 hours.</p>
            <a href="/">Return to Home Page</a>
        </div>
    </body>
    </html>
    """

# Admin routes
@app.route('/admin/login')
def admin_login():
    return render_template('admin_login.html')

@app.route('/admin/login', methods=['POST'])
def admin_login_post():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        session['admin_logged_in'] = True
        flash('Logged in successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    else:
        flash('Invalid username or password', 'error')
        return redirect(url_for('admin_login'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    applications = load_application_data()
    return render_template('admin_dashboard.html', applications=applications)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('You have been logged out', 'info')
    return redirect(url_for('admin_login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)