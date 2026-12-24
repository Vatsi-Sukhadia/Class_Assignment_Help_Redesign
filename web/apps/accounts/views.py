from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from apps.content.models import AssignmentRequest
from apps.content.models import ProjectRequest
from apps.content.models import StudyNote
from django.contrib import messages
from apps.content.forms import StudyNoteForm
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import StudentProfile

def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = form.save()

                StudentProfile.objects.create(
                    user=user,
                    contact_number=form.cleaned_data[
                        'contact_number'
                    ]
                )

            messages.success(
                request,
                "Registration successful! Please log in."
            )

            return redirect('student_login')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


@login_required(login_url='student_login')
def dashboard(request):

    if request.user.is_staff and request.user.is_active:
        return redirect('admin_dashboard')

    return render(request, 'accounts/dashboard.html')


@staff_member_required(login_url='student_login')
def admin_dashboard(request):
    return render(request, 'accounts/admin_dashboard.html')


@staff_member_required(login_url='student_login')
def admin_students(request):

    User = get_user_model()

    students = User.objects.filter(
        is_staff=False,
        is_superuser=False
    ).select_related('student_profile').order_by('username')

    return render(
        request,
        'accounts/admin_students.html',
        {
            'students': students,
            'total_students': students.count()
        }
    )

@staff_member_required(login_url='student_login')
def admin_assignment_requests(request):

    requests = AssignmentRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/admin_assignment_requests.html',
        {'requests': requests}
    )

@staff_member_required(login_url='student_login')
def admin_project_requests(request):

    requests = ProjectRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/admin_project_requests.html',
        {'requests': requests}
    )


@staff_member_required(login_url='student_login')
def admin_study_notes(request):

    notes = StudyNote.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/admin_study_notes.html',
        {'notes': notes}
    )


@staff_member_required(login_url='student_login')
def upload_study_note(request):
    if request.method == "POST":
        form = StudyNoteForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("admin_study_notes")

    else:
        form = StudyNoteForm()

    return render(
        request,
        "accounts/upload_study_note.html",
        {"form": form}
    )


@staff_member_required(login_url='student_login')
def delete_study_note(request, id):

    note = get_object_or_404(StudyNote, id=id)

    if request.method == "POST":
        note.delete()
        messages.success(request, "Study note deleted successfully!")
        return redirect('admin_study_notes')

    return render(
        request,
        'accounts/delete_study_note.html',
        {'note': note}
    )


@staff_member_required(login_url='student_login')
def edit_study_note(request, note_id):

    note = get_object_or_404(StudyNote, id=note_id)

    if request.method == "POST":
        form = StudyNoteForm(
            request.POST,
            request.FILES,
            instance=note
        )

        if form.is_valid():
            form.save()
            return redirect("admin_study_notes")

    else:
        form = StudyNoteForm(instance=note)

    return render(
        request,
        "accounts/edit_study_note.html",
        {"form": form}
    )

@staff_member_required(login_url='student_login')
def update_project_status(request, request_id, status):

    project_request = get_object_or_404(
        ProjectRequest, id=request_id
    )

    if request.method == "POST":

        if status in ['Approved', 'Rejected']:

            project_request.status = status
            project_request.save()

            messages.success(
                request,
                f"Project request {status} successfully!"
            )

    return redirect('admin_project_requests')


@staff_member_required(login_url='student_login')
def update_assignment_status(request, request_id, status):

    assignment_request = get_object_or_404(
        AssignmentRequest,
        id=request_id
    )

    if request.method == "POST":

        if status in ['Approved', 'Rejected']:

            assignment_request.status = status
            assignment_request.save()

            messages.success(
                request,
                f"Assignment request {status} successfully!"
            )

    return redirect('admin_assignment_requests')