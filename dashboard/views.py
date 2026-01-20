from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404,redirect
from jobs.models import Job,Application
from matcher.models import MatchResult
from resumes.models import Resume
from matcher.models import MatchResult
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from accounts.decorators import recruiter_required,candidate_required

# Create your views here.
@recruiter_required
def recruiter_dashboard(request):
    jobs = Job.objects.filter(recruiter=request.user)
    return render(request, 'dashboard/recruiter_dashboard.html', {
        'jobs': jobs
    })


@recruiter_required
def job_candidates(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    matches = (
        MatchResult.objects
        .filter(job=job)
        .select_related('resume__user')
        .order_by('-score')
    )

    candidates = []

    for m in matches:
        application = Application.objects.filter(
            candidate=m.resume.user,
            job=job
        ).first()

        candidates.append({
            'username': m.resume.user.username,
            'user_id': m.resume.user.id,
            'skills': m.resume.extracted_skills,
            'score': m.score,
            'status': application.status if application else None
        })

    return render(request, 'dashboard/job_candidates.html', {
        'job': job,
        'candidates': candidates
    })



@candidate_required
def candidate_dashboard(request):
    resume = Resume.objects.filter(user=request.user).first()
    jobs = Job.objects.filter(is_active=True).order_by('-created_at')

    job_data = []

    for job in jobs:
        match_score = None
        status = None

        if resume:
            match = MatchResult.objects.filter(resume=resume, job=job).first()
            if match:
                match_score = match.score

        application = Application.objects.filter(
            candidate=request.user,
            job=job
        ).first()

        if application:
            status = application.status

        job_data.append({
            'job': job,
            'match_score': match_score,
            'status': status
        })

    return render(request, 'dashboard/candidate_dashboard.html', {
        'resume': resume,
        'job_data': job_data
    })

@login_required
def dashboard_home(request):
    if request.user.groups.filter(name='Recruiter').exists():
        return redirect('recruiter_dashboard')

    if request.user.groups.filter(name='Candidate').exists():
        return redirect('candidate_dashboard')

    return redirect('/admin/')


@recruiter_required
def update_application_status(request, job_id, user_id, status):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    application = get_object_or_404(
        Application,
        job=job,
        candidate_id=user_id
    )

    if status in ['shortlisted', 'rejected']:
        application.status = status
        application.save()

        send_mail(
            subject='Application Status Update',
            message=(
                f"Hi {application.candidate.first_name},\n\n"
                f"Your application for '{job.title}' has been "
                f"{status.capitalize()}.\n\n"
                "Thank you for applying.\n\n"
                "Regards,\nAI Resume Matcher Team"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[application.candidate.email],
            fail_silently=True
        )

        messages.success(
            request,
            f"Candidate {application.candidate.username} {status.capitalize()}"
        )

    return redirect('job_candidates', job_id=job.id)



@candidate_required
def my_applications(request):
    applications = (
        Application.objects
        .filter(candidate=request.user)
        .select_related('job')
        .order_by('-applied_at')
    )

    data = []

    for app in applications:
        match = MatchResult.objects.filter(
            resume__user=request.user,
            job=app.job
        ).first()

        data.append({
            'job': app.job,
            'status': app.status,
            'applied_at': app.applied_at,
            'score': match.score if match else None
        })

    return render(request, 'dashboard/my_applications.html', {
        'applications': data
    })