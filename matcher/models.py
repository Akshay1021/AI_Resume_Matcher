from django.db import models
from resumes.models import Resume
from jobs.models import Job

# Create your models here.
class MatchResult(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)



class SkillRule(models.Model):
    skill_name = models.CharField(max_length=100, unique=True)
    weight = models.IntegerField(help_text="Weight out of 100")
    is_mandatory = models.BooleanField(default=False)


def __str__(self):
    return f"{self.resume.user.username} - {self.job.title}"