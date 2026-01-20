from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    skills = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'python, django, sql'
        })
    )
    class Meta:
        model = Job
        fields = ['title', 'description', 'min_experience']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Python Django Developer'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Job responsibilities and requirements'
            }),
            'required_skills': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'python, django, sql'
            }),
            'min_experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '2'
            }),
        }
