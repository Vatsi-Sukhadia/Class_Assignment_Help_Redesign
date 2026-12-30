from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('pricing/', views.pricing, name='pricing'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('assignment-help/', views.assignment_help, name='assignment_help'),
    path('project-help/', views.project_help, name='project_help'),
    path('study-notes/', views.study_notes, name='study_notes'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('exam-preparation/', views.exam_preparation, name='exam_preparation'),
    path('edit-study-plan/<int:pk>/', views.edit_study_plan, name='edit_study_plan'),
    path('delete-study-plan/<int:pk>/', views.delete_study_plan, name='delete_study_plan'),
    path('subject-guidance/', views.subject_guidance, name='subject_guidance'),
    path('edit-subject-guidance/<int:pk>/', views.edit_subject_guidance, name='edit_subject_guidance'),
    path(
    'delete-subject-guidance/<int:pk>/',
    views.delete_subject_guidance,
    name='delete_subject_guidance'
),
]