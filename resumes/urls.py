from django.urls import path
from .views import upload_resume,resume_success

urlpatterns = [
    path('upload/', upload_resume, name='upload_resume'),
    path('success/', resume_success, name='resume_success'),
]