"""
Simple test for enrollment functionality
"""
import unittest
from app import app

class TestEnrollmentFunctionality(unittest.TestCase):
    def setUp(self):
        """Set up test environment"""
        self.app = app.test_client()
        app.testing = True
    
    def test_index_page_loads(self):
        """Test that the index page loads correctly"""
        result = self.app.get('/')
        self.assertEqual(result.status_code, 200)
        # Check that course cards are present
        self.assertIn(b'Python Programming', result.data)
        self.assertIn(b'Enroll Now', result.data)
    
    def test_admission_page_loads(self):
        """Test that the admission page loads correctly"""
        result = self.app.get('/admission')
        self.assertEqual(result.status_code, 200)
        # Check that course selection is present
        self.assertIn(b'Course Interested In', result.data)
    
    def test_admission_page_with_course_param(self):
        """Test that the admission page pre-selects course when parameter is provided"""
        result = self.app.get('/admission?course=python')
        self.assertEqual(result.status_code, 200)
        # We can't easily test the JavaScript pre-selection in this test
        # But we can verify the page loads correctly with the parameter
    
    def test_course_options_in_admission_form(self):
        """Test that all expected course options are present in the admission form"""
        result = self.app.get('/admission')
        self.assertEqual(result.status_code, 200)
        
        # Check for all course options
        expected_courses = [
            b'Python Programming',
            b'Web Development',
            b'Data Science',
            b'Mobile App Development',
            b'AI & Machine Learning',
            b'Freelancing',
            b'Trading',
            b'Digital Marketing',
            b'AI & ChatGPT Training',
            b'Graphic Design'
        ]
        
        for course in expected_courses:
            self.assertIn(course, result.data, f"Course option {course} not found in admission form")

if __name__ == "__main__":
    unittest.main()