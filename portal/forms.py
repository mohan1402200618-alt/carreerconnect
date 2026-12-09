from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Job, Application


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(
        choices=[("applicant", "Applicant"), ("employer", "Employer")]
    )

    class Meta:
        model = User
        fields = ["username", "email", "role", "password1", "password2"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            "title", "company_name", "location", "job_type",
            "description", "requirements", "salary_range", "is_open"
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "requirements": forms.Textarea(attrs={"rows": 4}),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_note", "resume"]
        widgets = {
            "cover_note": forms.Textarea(attrs={
                "rows": 5,
                "placeholder": "Briefly explain why you are interested in this role."
            })
        }

    def clean_resume(self):
        resume = self.cleaned_data.get("resume")

        if resume:
            if not resume.name.lower().endswith(".pdf"):
                raise forms.ValidationError("Please upload a PDF resume.")

            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Resume must be smaller than 5 MB.")

        return resume


class StyledFormMixin:
    def apply_styles(self):
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class StyledRegisterForm(RegisterForm, StyledFormMixin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_styles()


class StyledJobForm(JobForm, StyledFormMixin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_styles()


class StyledApplicationForm(ApplicationForm, StyledFormMixin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_styles()