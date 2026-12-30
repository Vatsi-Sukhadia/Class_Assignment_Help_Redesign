from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .forms import RegisterForm
from .models import StudentProfile


class AccountsTests(TestCase):

    def setUp(self):

        self.existing_user = User.objects.create_user(
            first_name='Existing',
            last_name='Student',
            username='existing_student',
            email='existing@example.com',
            password='Research!Cloud#842'
        )

        StudentProfile.objects.create(
            user=self.existing_user,
            contact_number='9876543210'
        )

        self.valid_data = {
            'first_name': 'Test',
            'last_name': 'Student',
            'username': 'new_student',
            'email': 'newstudent@example.com',
            'contact_number': '9876543211',
            'password1': 'Learning!Cloud#583',
            'password2': 'Learning!Cloud#583'
        }

    # Test 1: Required first name and last name
    def test_required_names(self):

        data = self.valid_data.copy()
        data['first_name'] = ''
        data['last_name'] = ''

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('first_name', form.errors)
        self.assertIn('last_name', form.errors)

    # Test 2: Duplicate username validation
    def test_duplicate_username(self):

        data = self.valid_data.copy()
        data['username'] = 'existing_student'

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('username', form.errors)

    # Test 3: Duplicate email validation
    def test_duplicate_email(self):

        data = self.valid_data.copy()
        data['email'] = 'existing@example.com'

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    # Test 4: Invalid email validation
    def test_invalid_email(self):

        data = self.valid_data.copy()
        data['email'] = 'invalid-email'

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    # Test 5: Invalid contact number validation
    def test_invalid_contact_number(self):

        invalid_numbers = [
            '12345',
            '123456789',
            '12345678901',
            '12345abc90'
        ]

        for number in invalid_numbers:

            with self.subTest(contact_number=number):

                data = self.valid_data.copy()
                data['contact_number'] = number

                form = RegisterForm(data=data)

                self.assertFalse(form.is_valid())
                self.assertIn('contact_number', form.errors)

    # Test 6: Password mismatch validation
    def test_password_mismatch(self):

        data = self.valid_data.copy()
        data['password2'] = 'DifferentPassword123!'

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('password2', form.errors)

    # Test 7: Weak password validation
    def test_weak_password(self):

        data = self.valid_data.copy()
        data['password1'] = '123'
        data['password2'] = '123'

        form = RegisterForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('password2', form.errors)

    # Test 8: Successful registration
    def test_successful_registration(self):

        response = self.client.post(
            reverse('register'),
            self.valid_data
        )

        self.assertRedirects(
            response,
            reverse('student_login'),
            fetch_redirect_response=False
        )

        user = User.objects.get(username='new_student')

        self.assertEqual(
            user.email,
            self.valid_data['email']
        )

        self.assertTrue(
            user.check_password(self.valid_data['password1'])
        )

        self.assertTrue(
            StudentProfile.objects.filter(
                user=user,
                contact_number='9876543211'
            ).exists()
        )

    # Test 9: Successful login
    def test_successful_login(self):

        response = self.client.post(
            reverse('student_login'),
            {
                'username': 'existing_student',
                'password': 'Research!Cloud#842'
            }
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(
            self.client.session.get('_auth_user_id'),
            str(self.existing_user.pk)
        )

    # Test 10: Invalid login
    def test_invalid_login(self):

        response = self.client.post(
            reverse('student_login'),
            {
                'username': 'existing_student',
                'password': 'WrongPassword'
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertNotIn(
            '_auth_user_id',
            self.client.session
        )

    # Test 11: Dashboard access without login
    def test_dashboard_requires_login(self):

        response = self.client.get(
            reverse('student_dashboard')
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            response.url.startswith(
                reverse('student_login')
            )
        )