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