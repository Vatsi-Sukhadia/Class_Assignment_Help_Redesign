from django import forms
from .models import AssignmentRequest
from .models import ProjectRequest
from .models import StudyNote
from .models import ExamPreparation
from .models import SubjectGuidance
from django.utils import timezone


class AssignmentRequestForm(forms.ModelForm):

    class Meta:
        model = AssignmentRequest

        fields = [
            'subject',
            'title',
            'description',
            'deadline'
        ]

        widgets = {
            'subject': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'title': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4
                }
            ),
            'deadline': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
        }

    def clean_deadline(self):
        deadline = self.cleaned_data['deadline']

        if deadline < timezone.localdate():
            raise forms.ValidationError(
                "Assignment deadline cannot be in the past."
            )

        return deadline

    def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            self.fields['deadline'].widget.attrs['min'] = (
            timezone.localdate().isoformat()
        )



class ProjectRequestForm(forms.ModelForm):

    class Meta:
        model = ProjectRequest

        fields = [
            'project_title',
            'subject',
            'technology',
            'description',
            'deadline'
        ]

        widgets = {
            'project_title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter project title'
                }
            ),

            'subject': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject'
                }
            ),

            'technology': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Python, Django, HTML'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Describe your project'
                }
            ),

            'deadline': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
        }

    def clean_deadline(self):
        deadline = self.cleaned_data['deadline']

        if deadline < timezone.localdate():
            raise forms.ValidationError(
                "Project deadline cannot be in the past."
            )

        return deadline

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['deadline'].widget.attrs['min'] = (
            timezone.localdate().isoformat()
        )

class StudyNoteForm(forms.ModelForm):

    class Meta:
        model = StudyNote

        fields = [
            'title',
            'subject',
            'description',
            'notes_file'
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'subject': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 4}
            ),
            'notes_file': forms.ClearableFileInput(
                attrs={'class': 'form-control'}
            ),
        }


class ExamPreparationForm(forms.ModelForm):

    exam_date = forms.DateField(required=True)

    exam_type = forms.ChoiceField(choices=[
        ('Internal', 'Internal Exam'),
        ('External', 'External Exam'),
        ('Practical', 'Practical Exam'),
    ])

    study_hours = forms.IntegerField(
        min_value=1,
        max_value=24
    )

    class Meta:
        model = ExamPreparation
        fields = [
            'subject',
            'exam_date',
            'exam_type',
            'study_hours'
        ]

    def clean_exam_date(self):

        exam_date = self.cleaned_data['exam_date']

        if exam_date <= timezone.localdate():
            raise forms.ValidationError(
                "Exam date must be a future date."
            )

        return exam_date


class SubjectGuidanceForm(forms.ModelForm):

    class Meta:

        model = SubjectGuidance

        fields = [
            'subject',
            'topic',
            'difficulty'
        ]

        widgets = {

            'subject': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject name'
                }
            ),

            'topic': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter topic name'
                }
            ),

            'difficulty': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Describe your difficulty',
                    'rows': 4
                }
            )
        }