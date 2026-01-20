from django.urls import path
from .views import job_detail,apply_job,create_job,edit_job,close_job  

urlpatterns = [
    path('<int:job_id>/', job_detail, name='job_detail'),
    path('<int:job_id>/apply/', apply_job, name='apply_job'),
    path('create/', create_job, name='create_job'),
    path('<int:job_id>/edit/', edit_job, name='edit_job'),
    path('<int:job_id>/close/', close_job, name='close_job'),
]