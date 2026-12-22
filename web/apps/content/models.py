from django.db import models
from django.contrib.auth.models import User


class AssignmentRequest(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    subject = models.CharField(max_length=100)

    title = models.CharField(max_length=200)

    description = models.TextField()

    deadline = models.DateField()

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ProjectRequest(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    project_title = models.CharField(max_length=200)

    subject = models.CharField(max_length=100)

    technology = models.CharField(max_length=100)

    description = models.TextField()

    deadline = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
            ('Rejected', 'Rejected')
        ],
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.project_title


class StudyNote(models.Model):

    title = models.CharField(max_length=200)

    subject = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    notes_file = models.FileField(
        upload_to='study_notes/'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title



class ExamPreparation(models.Model):

    student = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)

    subject = models.CharField(max_length=100)

    exam_date = models.DateField(null=True, blank=True)

    exam_type = models.CharField(
    max_length=50,
    null=True,
    blank=True
)

    study_hours = models.PositiveIntegerField(
    null=True,
    blank=True
)
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.subject


class SubjectGuidance(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    subject = models.CharField(max_length=100)

    topic = models.CharField(max_length=200)

    difficulty = models.TextField()

    guidance = models.TextField(blank=True)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.topic