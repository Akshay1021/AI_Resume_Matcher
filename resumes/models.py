from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Resume(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    resume_file = models.FileField(upload_to='resumes/')
    parsed_text = models.TextField(blank=True, null=True)
    extracted_skills = models.JSONField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)



def __str__(self):
    return f"Resume of {self.user.username}"