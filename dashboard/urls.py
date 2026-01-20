from django.urls import path
from .views import recruiter_dashboard, job_candidates, candidate_dashboard, dashboard_home,update_application_status, my_applications

urlpatterns = [
    path('', dashboard_home, name='dashboard_home'),
    path('recruiter/', recruiter_dashboard, name='recruiter_dashboard'),
    path('job/<int:job_id>/', job_candidates, name='job_candidates'),
    path('candidate/', candidate_dashboard, name='candidate_dashboard'),
    path(
    'job/<int:job_id>/candidate/<int:user_id>/<str:status>/',
    update_application_status,
    name='update_application_status'),
    path('my-applications/', my_applications, name='my_applications'),

]