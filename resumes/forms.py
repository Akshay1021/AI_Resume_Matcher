from django import forms
from .models import Resume

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['resume_file']

    def clean_resume_file(self):
        file = self.cleaned_data.get('resume_file')
        if not file.name.endswith(('.pdf', '.doc', '.docx')):
            raise forms.ValidationError("Only PDF or DOC/DOCX allowed")
        return file