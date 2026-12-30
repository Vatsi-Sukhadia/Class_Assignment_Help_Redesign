from django.db import models
from django.conf import settings
from django.core.validators import RegexValidator


contact_number_validator = RegexValidator(
    regex=r'^\+?[0-9]{7,15}$',
    message="Enter a valid contact number containing 7 to 15 digits."
)


class StudentProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    contact_number = models.CharField(
        max_length=16,
        validators=[contact_number_validator]
    )

    def __str__(self):
        return self.user.username