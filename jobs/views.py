from django.shortcuts import render, get_object_or_404,redirect
from .models import Job
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Application
from django.core.mail import send_mail
from django.conf import settings
from accounts.decorators import recruiter_required,candidate_required
from .forms import JobForm
from matcher.utils import generate_match
from resumes.models import Resume


# Create your views here.
@login_required
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobs/job_detail.html', {
        'job': job
    })


@candidate_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if not job.is_active:
        messages.error(request, "This job is no longer accepting applications.")
        return redirect('candidate_dashboard')

    application, created = Application.objects.get_or_create(
        candidate=request.user,
        job=job
    )

    if created:
        messages.success(request, "Successfully applied for the job.")
    else:
        messages.warning(request, "You have already applied to this job.")

    return redirect('job_detail', job_id=job.id)


@recruiter_required
def create_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user

            skills_text = form.cleaned_data['skills']
            job.required_skills = [
                s.strip().lower()
                for s in skills_text.split(',')
                if s.strip()
            ]

            job.save()

            for resume in Resume.objects.all():
                generate_match(resume, job)

            messages.success(request, "Job posted successfully")
            return redirect('recruiter_dashboard')

        else:
            messages.error(request, "Please fix the errors below")

    else:
        form = JobForm()

    return render(request, 'jobs/create_job.html', {'form': form})


@recruiter_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job.title = form.cleaned_data['title']
            job.description = form.cleaned_data['description']
            job.min_experience = form.cleaned_data['min_experience']

            skills_text = form.cleaned_data['skills']
            job.required_skills = [
                s.strip().lower()
                for s in skills_text.split(',')
                if s.strip()
            ]

            job.save()
            messages.success(request, "Job updated successfully")
            return redirect('recruiter_dashboard')
    else:
        form = JobForm(initial={
            'title': job.title,
            'description': job.description,
            'min_experience': job.min_experience,
            'skills': ', '.join(job.required_skills)
        })

    return render(request, 'jobs/edit_job.html', {
        'form': form,
        'job': job
    })



@recruiter_required
def close_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)
    job.is_active = False
    job.save()
    messages.warning(request, "Job closed successfully")
    return redirect('recruiter_dashboard')