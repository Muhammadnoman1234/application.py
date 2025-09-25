# Admin Panel Guide

This guide explains how to use the admin panel for managing admission applications.

## Accessing the Admin Panel

1. Navigate to `http://127.0.0.1:5000/admin/login` in your browser
2. Enter the following credentials:
   - Username: codewiseinstitute178@gmail.com
   - Password: Noman12345678@

## Admin Panel Features

### Dashboard Overview
- View statistics of total applications
- See breakdown by course
- Access all submitted applications in a table format

### Application Management
- View all submitted applications in a sortable table
- Search applications by any field
- See applicant details including:
  - Full name
  - Email address
  - Phone number
  - Course of interest
  - Application date

## Security Notes

- Always logout when finished using the admin panel
- Do not share your admin credentials
- In a production environment, consider:
  - Using environment variables for credentials
  - Implementing two-factor authentication
  - Adding rate limiting to prevent brute force attacks
  - Using HTTPS for secure communication

## Data Storage

Application data is stored in a local file called `applications.json`. This file contains:
- All form fields submitted by applicants
- Timestamp of submission
- Data is stored in JSON format for easy parsing

## Troubleshooting

If you cannot access the admin panel:
1. Verify the Flask application is running
2. Check that you're using the correct credentials
3. Ensure you're accessing the correct URL (`/admin/login`)

If you see a "Permission Denied" error:
1. Check file permissions on the application directory
2. Ensure the Flask process has write access to create `applications.json`