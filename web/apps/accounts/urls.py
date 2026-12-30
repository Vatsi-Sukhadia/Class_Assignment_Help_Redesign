from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import dashboard

urlpatterns = [
    path('register/', views.register, name='register'),
    path(
    'login/',
    auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ),
    name='student_login'
),

    path(
        'logout/',
        auth_views.LogoutView.as_view(
            next_page='home'
        ),
        name='student_logout'
    ),

    path('dashboard/', dashboard, name='student_dashboard'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path(
    'admin-assignment-requests/',
    views.admin_assignment_requests,
    name='admin_assignment_requests'
),

path(
    'admin-project-requests/',
    views.admin_project_requests,
    name='admin_project_requests'
),

path(
    'admin-study-notes/',
    views.admin_study_notes,
    name='admin_study_notes'
),

path(
    'upload-study-note/',
    views.upload_study_note,
    name='upload_study_note'
),

path(
    'delete-study-note/<int:id>/',
    views.delete_study_note,
    name='delete_study_note'
),

path(
    'edit-study-note/<int:note_id>/',
    views.edit_study_note,
    name='edit_study_note'
),

path(
    'update-project-status/<int:request_id>/<str:status>/',
    views.update_project_status,
    name='update_project_status'
),

path(
    'update-assignment-status/<int:request_id>/<str:status>/',
    views.update_assignment_status,
    name='update_assignment_status'
),

path(
    'admin-students/',
    views.admin_students,
    name='admin_students'
),
]