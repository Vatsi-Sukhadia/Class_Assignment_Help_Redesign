
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import AssignmentRequestForm, ProjectRequestForm
from .models import StudyNote
from .models import AssignmentRequest, ProjectRequest
from apps.content.forms import StudyNoteForm
from django.contrib.admin.views.decorators import staff_member_required
from .models import ExamPreparation
from datetime import date, timedelta
from .models import SubjectGuidance
from .forms import ExamPreparationForm
from .forms import SubjectGuidanceForm
from django.utils import timezone

def home(request):
    return render(request, 'home.html')

def pricing(request):
    return render(request, 'public/pricing.html')



def contact(request):
    return render(request, 'public/contact.html')

def services(request):
    return render(request, 'public/services.html')


@login_required(login_url='student_login')
def assignment_help(request):

    if request.method == 'POST':
        form = AssignmentRequestForm(request.POST)

        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.student = request.user
            assignment.save()

            messages.success(
                request,
                'Your assignment request was submitted successfully!'
            )

            return redirect('assignment_help')

    else:
        form = AssignmentRequestForm()

    return render(
        request,
        'assignment_help.html',
        {'form': form}
    )


@login_required(login_url='student_login')
def project_help(request):

    if request.method == 'POST':
        form = ProjectRequestForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.student = request.user
            project.save()

            messages.success(
                request,
                'Your project request was submitted successfully!'
            )

            return redirect('project_help')

    else:
        form = ProjectRequestForm()

    return render(
        request,
        'project_help.html',
        {'form': form}
    )




@login_required
def my_requests(request):

    assignments = AssignmentRequest.objects.filter(
        student=request.user
    ).order_by('-created_at')

    projects = ProjectRequest.objects.filter(
        student=request.user
    ).order_by('-created_at')

    study_plans = ExamPreparation.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(request, 'my_requests.html', {
        'assignments': assignments,
        'projects': projects,
        'study_plans': study_plans
    })

@login_required(login_url='student_login')
def study_notes(request):

    notes = StudyNote.objects.all().order_by('-created_at')

    return render(
        request,
        'study_notes.html',
        {'notes': notes}
    )


@staff_member_required(login_url='student_login')
def upload_study_note(request):

    if request.method == 'POST':
        form = StudyNoteForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Study notes uploaded successfully!'
            )

            return redirect('admin_study_notes')

    else:
        form = StudyNoteForm()

    return render(
        request,
        'accounts/upload_study_note.html',
        {'form': form}
    )


@login_required(login_url='student_login')
def exam_preparation(request):

    form = ExamPreparationForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():

        plan = form.save(commit=False)
        plan.student = request.user
        plan.save()

        messages.success(
            request,
            "Study plan created successfully!"
        )

        return redirect('exam_preparation')

    materials = ExamPreparation.objects.filter(
        student=request.user
    ).order_by('-created_at')

    study_timetable = []
    today = date.today()

    for plan in materials:

        if not plan.exam_date or not plan.study_hours:
            continue

        days = (plan.exam_date - today).days

        if days <= 0:
            continue

        timetable = []

        for i in range(days):

            study_date = today + timedelta(days=i)

            if i == days - 1:
                activity = "Final Revision"

            elif i % 3 == 2:
                activity = "Practice Questions"

            else:
                activity = "Concept Study"

            timetable.append({
                'date': study_date,
                'hours': plan.study_hours,
                'activity': activity
            })

        study_timetable.append({
            'subject': plan.subject,
            'timetable': timetable
        })

    return render(
        request,
        
        'content/exam_preparation.html',
        {
            'materials': materials,
            'study_timetable': study_timetable,
            'form': form,
            'min_exam_date': timezone.localdate() + timedelta(days=1)
        }
    )

@login_required(login_url='student_login')
def edit_study_plan(request, pk):

    plan = get_object_or_404(
        ExamPreparation,
        pk=pk,
        student=request.user
    )

    form = ExamPreparationForm(
        request.POST if request.method == "POST" else None,
        instance=plan
    )

    if request.method == "POST" and form.is_valid():

        form.save()

        messages.success(
            request,
            "Study plan updated successfully!"
        )

        return redirect('exam_preparation')

    return render(
        request,
        
        'content/edit_study_plan.html',
        {
            'plan': plan,
            'form': form,
            'min_exam_date': timezone.localdate() + timedelta(days=1)
        }
    )


@login_required(login_url='student_login')
def delete_study_plan(request, pk):

    plan = get_object_or_404(
        ExamPreparation,
        pk=pk,
        student=request.user
    )

    if request.method == "POST":

        plan.delete()

        messages.success(
            request,
            "Study plan deleted successfully!"
        )

    return redirect('exam_preparation')


@login_required(login_url='student_login')
def subject_guidance(request):

    form = SubjectGuidanceForm(
        request.POST if request.method == 'POST'
        else None
    )

    if request.method == 'POST' and form.is_valid():

        item = form.save(commit=False)

        item.student = request.user

        item.guidance = (
            f"Focus on the basics of {item.topic} "
            f"in {item.subject}. Practice regularly "
            f"and revise important concepts."
        )

        item.save()

        messages.success(
            request,
            "Subject guidance generated successfully!"
        )

        return redirect('subject_guidance')

    guidance_list = SubjectGuidance.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(
        request,
        'content/subject_guidance.html',
        {
            'form': form,
            'guidance_list': guidance_list
        }
    )

@login_required(login_url='student_login')
def edit_subject_guidance(request, pk):

    item = get_object_or_404(
        SubjectGuidance,
        pk=pk,
        student=request.user
    )

    form = SubjectGuidanceForm(
        request.POST if request.method == 'POST'
        else None,
        instance=item
    )

    if request.method == 'POST' and form.is_valid():

        item = form.save(commit=False)

        item.guidance = (
            f"Focus on the basics of {item.topic} "
            f"in {item.subject}. Practice regularly "
            f"and revise important concepts."
        )

        item.save()

        messages.success(
            request,
            "Subject guidance updated successfully!"
        )

        return redirect('subject_guidance')

    return render(
        request,
        'content/edit_subject_guidance.html',
        {
            'form': form,
            'item': item
        }
    )

@login_required(login_url='student_login')
def delete_subject_guidance(request, pk):

    item = get_object_or_404(
        SubjectGuidance,
        pk=pk,
        student=request.user
    )

    if request.method == "POST":

        item.delete()

        messages.success(
            request,
            "Subject guidance deleted successfully!"
        )

    return redirect('subject_guidance')