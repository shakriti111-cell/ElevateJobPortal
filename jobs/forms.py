from django import forms
from .models import Job
from .models import JobApplication

class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            "title",
            "description",
            "location",
            "salary",
            "job_type",
        ]

        widgets = {
            "description": forms.Textarea(attrs={
                "rows": 5
            }),
        }

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["cover_letter"]

        widgets = {
            "cover_letter": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Explain why you are interested in this job..."
                }
            ),
        }


from .models import ContactMessage

class ContactForm(forms.ModelForm):

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]

        widgets = {
            "message": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Write your message here..."
                }
            ),
        }

class ApplicationStatusForm(forms.ModelForm):

    class Meta:
        model = JobApplication
        fields = ["status"]
