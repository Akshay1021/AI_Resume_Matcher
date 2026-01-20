from django.contrib.auth.models import Group

def is_candidate(user):
    return user.groups.filter(name='Candidate').exists()

def is_recruiter(user):
    return user.groups.filter(name='Recruiter').exists()