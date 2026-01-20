from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm
from .models import Resume
from .utils import extract_text_from_pdf, extract_text_from_docx
import os
from matcher.utils import extract_skills_from_text
from django.contrib import messages
from accounts.decorators import candidate_required

# Create your views here.
@candidate_required
def upload_resume(request):
    resume, created = Resume.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES, instance=resume)
        if form.is_valid():
            resume = form.save()
            file_path = resume.resume_file.path
            extension = os.path.splitext(file_path)[1].lower()

            if extension == '.pdf':
                 resume.parsed_text = extract_text_from_pdf(file_path)
            elif extension == '.docx':
                 resume.parsed_text = extract_text_from_docx(file_path)

                 
            resume.extracted_skills = extract_skills_from_text(resume.parsed_text)

            resume.save()

            messages.success(request, "Resume uploaded successfully")
            return redirect('resume_success')

    else:
        form = ResumeUploadForm(instance=resume)

    return render(request, 'resumes/upload_resume.html', {'form': form})

def resume_success(request):
    return render(request, 'resumes/resume_success.html')



