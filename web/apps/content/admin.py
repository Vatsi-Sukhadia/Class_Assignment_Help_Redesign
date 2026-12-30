from django.contrib import admin

from .models import (
    AssignmentRequest,
    ProjectRequest,
    StudyNote
)
from .models import ExamPreparation

admin.site.register(AssignmentRequest)
admin.site.register(ProjectRequest)
admin.site.register(StudyNote)

@admin.register(ExamPreparation)
class ExamPreparationAdmin(admin.ModelAdmin):

    list_display = (
        'subject',
        'student',
        'exam_date',
        'exam_type',
        'study_hours',
        'created_at'
    )

    search_fields = ('subject', 'student__username')

    list_filter = ('exam_type', 'exam_date')