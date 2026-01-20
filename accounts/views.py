from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from resumes.models import Resume
from matcher.models import MatchResult
from django.contrib.auth import logout, login
from django.contrib import messages
from django.contrib.auth.models import User,Group
from .forms import RegisterForm

# Create your views here.
@login_required
def profile(request):
    resume = Resume.objects.filter(user=request.user).first()
    match_count = 0

    if resume:
        match_count = MatchResult.objects.filter(resume=resume).count()

    return render(request, 'accounts/profile.html', {
        'resume': resume,
        'match_count': match_count
    })


def custom_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully")
    return redirect('login')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            full_name = form.cleaned_data['full_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']

            if User.objects.filter(username=email).exists():
                messages.error(request, "User already exists")
                return redirect('register')

            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

            # Split full name
            name_parts = full_name.split()
            user.first_name = name_parts[0]
            if len(name_parts) > 1:
                user.last_name = " ".join(name_parts[1:])
            user.save()

            group = Group.objects.get(name=role)
            user.groups.add(group)

            login(request, user)

            messages.success(request, "Registration successful")
            return redirect('dashboard_home')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})