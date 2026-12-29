from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import contact_number_validator


class RegisterForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True
    )

    last_name = forms.CharField(
        max_length=150,
        required=True
    )

    email = forms.EmailField(
        required=True
    )

    contact_number = forms.CharField(
        max_length=16,
        required=True,
        validators=[contact_number_validator],
        widget=forms.TextInput(
            attrs={'type': 'tel'}
        )
    )

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'contact_number',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            'first_name': 'Enter your first name',
            'last_name': 'Enter your last name',
            'username': 'Enter your username',
            'email': 'Enter your email',
            'contact_number': 'Enter your contact number',
            'password1': 'Enter your password',
            'password2': 'Confirm your password'
        }

        for field_name, placeholder in placeholders.items():
            self.fields[field_name].widget.attrs.update({
                'class': 'form-control',
                'placeholder': placeholder
            })

    # Contact Number Validation
    def clean_contact_number(self):

        contact_number = self.cleaned_data['contact_number'].strip()

        if (
            len(contact_number) != 10
            or not contact_number.isascii()
            or not contact_number.isdigit()
        ):
            raise forms.ValidationError(
                "Contact number must contain exactly 10 digits."
            )

        return contact_number

    # Duplicate Email Validation
    def clean_email(self):

        email = self.cleaned_data['email'].strip()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )

        return email