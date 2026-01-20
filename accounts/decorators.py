from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def recruiter_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.groups.filter(name='Recruiter').exists():
            return view_func(request, *args, **kwargs)

        messages.error(request, "Access denied. Recruiter only.")
        return redirect('dashboard_home')
    return wrapper


def candidate_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.groups.filter(name='Candidate').exists():
            return view_func(request, *args, **kwargs)

        messages.error(request, "Access denied. Candidate only.")
        return redirect('dashboard_home')
    return wrapper
