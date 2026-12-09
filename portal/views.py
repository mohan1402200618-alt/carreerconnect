from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from .decorators import role_required
from .forms import StyledRegisterForm, StyledJobForm, StyledApplicationForm
from .models import UserProfile, Job, Application


class CareerConnectLoginView(LoginView):
    template_name = "registration/login.html"

    def get_success_url(self):
        return reverse("dashboard")


def home(request):
    jobs = Job.objects.filter(is_open=True)[:6]
    return render(request, "portal/home.html", {"jobs": jobs})


def register(request):
    if request.method == "POST":
        form = StyledRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(
                user=user,
                role=form.cleaned_data["role"]
            )
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect("dashboard")
    else:
        form = StyledRegisterForm()

    return render(request, "portal/register.html", {"form": form})


@login_required
def dashboard(request):
    if request.user.is_superuser:
        return redirect("/admin/")

    profile = get_object_or_404(UserProfile, user=request.user)

    if profile.role == "employer":
        jobs = Job.objects.filter(employer=request.user)
        applications = Application.objects.filter(
            job__employer=request.user
        )
        return render(
            request,
            "portal/employer_dashboard.html",
            {"jobs": jobs, "applications": applications}
        )

    applications = Application.objects.filter(applicant=request.user)
    return render(
        request,
        "portal/applicant_dashboard.html",
        {"applications": applications}
    )


def job_list(request):
    query = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    job_type = request.GET.get("job_type", "").strip()

    jobs = Job.objects.filter(is_open=True)

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query)
            | Q(company_name__icontains=query)
            | Q(description__icontains=query)
        )

    if location:
        jobs = jobs.filter(location__icontains=location)

    if job_type in dict(Job.JOB_TYPES):
        jobs = jobs.filter(job_type=job_type)

    return render(
        request,
        "portal/job_list.html",
        {
            "jobs": jobs,
            "query": query,
            "location": location,
            "job_type": job_type,
            "job_types": Job.JOB_TYPES
        }
    )


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_open=True)
    already_applied = False

    if request.user.is_authenticated:
        already_applied = Application.objects.filter(
            job=job,
            applicant=request.user
        ).exists()

    return render(
        request,
        "portal/job_detail.html",
        {
            "job": job,
            "already_applied": already_applied
        }
    )


@login_required
@role_required("employer")
def job_create(request):
    if request.method == "POST":
        form = StyledJobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            messages.success(request, "Job posted successfully!")
            return redirect("dashboard")
    else:
        form = StyledJobForm()

    return render(
        request,
        "portal/form.html",
        {"form": form, "title": "Post a Job"}
    )


@login_required
@role_required("employer")
def job_edit(request, pk):
    job = get_object_or_404(
        Job,
        pk=pk,
        employer=request.user
    )

    if request.method == "POST":
        form = StyledJobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            messages.success(request, "Job updated successfully!")
            return redirect("dashboard")
    else:
        form = StyledJobForm(instance=job)

    return render(
        request,
        "portal/form.html",
        {"form": form, "title": "Edit Job"}
    )


@login_required
@role_required("employer")
def job_delete(request, pk):
    job = get_object_or_404(
        Job,
        pk=pk,
        employer=request.user
    )

    if request.method == "POST":
        job.delete()
        messages.success(request, "Job deleted successfully!")
        return redirect("dashboard")

    return render(
        request,
        "portal/confirm_delete.html",
        {"job": job}
    )


@login_required
@role_required("applicant")
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk, is_open=True)

    if Application.objects.filter(
        job=job,
        applicant=request.user
    ).exists():
        messages.warning(
            request,
            "You have already applied for this job."
        )
        return redirect("job_detail", pk=pk)

    form = StyledApplicationForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == "POST":
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            messages.success(
                request,
                "Application submitted successfully!"
            )
            return redirect("dashboard")

    return render(
        request,
        "portal/form.html",
        {
            "form": form,
            "title": f"Apply for {job.title}"
        }
    )


@login_required
@role_required("employer")
def update_application_status(request, pk):
    application = get_object_or_404(
        Application,
        pk=pk,
        job__employer=request.user
    )

    if request.method == "POST":
        new_status = request.POST.get("status")
        valid_statuses = dict(Application.STATUS_CHOICES)

        if new_status in valid_statuses:
            application.status = new_status
            application.save()
            messages.success(
                request,
                "Application status updated."
            )

    return redirect("dashboard")