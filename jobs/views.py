from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import JobForm
from django.shortcuts import get_object_or_404
from .models import Job, JobApplication
from .forms import JobForm, JobApplicationForm
from django.contrib import messages
from .forms import ContactForm
from .forms import ApplicationStatusForm


@login_required
def create_job(request):

    if request.user.role != "EMPLOYER":
        messages.error(request, "Only employers can post jobs.")
        return redirect("home")

    if request.method == "POST":
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.company = request.user
            job.save()

            messages.success(request, "Job posted successfully!")
            return redirect("job_list")

    else:
        form = JobForm()

    return render(request, "jobs/create_job.html", {"form": form})

from django.core.paginator import Paginator
from .models import Job


def job_list(request):
    jobs = Job.objects.all().order_by("-created_at")

    paginator = Paginator(jobs, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "jobs/job_list.html", {
        "page_obj": page_obj
    })

@login_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.user != job.company or request.user.role != "EMPLOYER":
        messages.error(request, "You are not allowed to edit this job.")
        return redirect("job_list")

    if request.method == "POST":
        form = JobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            messages.success(request, "Job updated successfully!")
            return redirect("job_list")
    else:
        form = JobForm(instance=job)

    return render(request, "jobs/edit_job.html", {"form": form})


@login_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.user != job.company or request.user.role != "EMPLOYER":
        messages.error(request, "You are not allowed to delete this job.")
        return redirect("job_list")

    if request.method == "POST":
        job.delete()
        messages.success(request, "Job deleted successfully!")
        return redirect("job_list")

    return render(request, "jobs/delete_job.html", {"job": job})

@login_required

@login_required
def apply_job(request, job_id):

    # Get the selected job
    job = get_object_or_404(Job, id=job_id)

    # Check whether the user is a job seeker
    if request.user.role != "JOB_SEEKER":
        messages.error(request, "Only job seekers can apply.")
        return redirect("job_list")

    # Check whether the user has already applied
    if JobApplication.objects.filter(
        job=job,
        applicant=request.user
    ).exists():
        messages.error(request, "You have already applied for this job.")
        return redirect("job_list")

    # Process the application form
    if request.method == "POST":
        form = JobApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()

            messages.success(request, "Your application was submitted!")
            return redirect("job_list")

    else:
        form = JobApplicationForm()

    return render(
        request,
        "jobs/apply_job.html",
        {"form": form, "job": job}
    )


@login_required
def employer_dashboard(request):

    if request.user.role != "EMPLOYER":
        messages.error(request, "Access denied.")
        return redirect("home")

    jobs = Job.objects.filter(
        company=request.user
    ).prefetch_related("applications")

    total_applications = sum(
        job.applications.count() for job in jobs
    )

    return render(
        request,
        "jobs/employer_dashboard.html",
        {
            "jobs": jobs,
            "total_applications": total_applications,
        }
    )

@login_required
def view_applications(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    if request.user != job.company or request.user.role != "EMPLOYER":
        messages.error(request, "You are not allowed to view these applications.")
        return redirect("home")

    applications = JobApplication.objects.filter(
        job=job
    ).select_related("applicant").order_by("-applied_at")

    return render(
        request,
        "jobs/view_applications.html",
        {
            "job": job,
            "applications": applications
        }
    )

@login_required
def job_seeker_dashboard(request):

    if request.user.role != "JOB_SEEKER":
        messages.error(request, "Access denied.")
        return redirect("home")

    applications = JobApplication.objects.filter(
        applicant=request.user
    ).select_related("job", "job__company").order_by("-applied_at")

    return render(
        request,
        "jobs/job_seeker_dashboard.html",
        {"applications": applications}
    )


def contact(request):

    submitted = False

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            submitted = True
            form = ContactForm()

    else:
        form = ContactForm()

    return render(
        request,
        "accounts/contact.html",
        {
            "form": form,
            "submitted": submitted
        }
    )


@login_required
def update_application_status(request, application_id):

    application = get_object_or_404(
        JobApplication,
        id=application_id
    )

    # Only the employer who owns the job can update its applications
    if (
        request.user.role != "EMPLOYER"
        or application.job.company != request.user
    ):
        messages.error(request, "You are not authorised to update this application.")
        return redirect("home")

    if request.method == "POST":
        form = ApplicationStatusForm(
            request.POST,
            instance=application
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Application status updated successfully."
            )

            return redirect(
                "view_applications",
                job_id=application.job.id
            )

    else:
        form = ApplicationStatusForm(instance=application)

    return render(
        request,
        "jobs/update_application_status.html",
        {
            "form": form,
            "application": application
        }
    )
