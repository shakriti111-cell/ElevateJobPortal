from django.urls import path
from . import views

urlpatterns = [
    path(
    "applications/<int:job_id>/",
    views.view_applications,
    name="view_applications"
),
    path(
    "job-seeker-dashboard/",
    views.job_seeker_dashboard,
    name="job_seeker_dashboard"
),
    path(
    "update-application-status/<int:application_id>/",
    views.update_application_status,
    name="update_application_status"
),

    path("contact/", views.contact, name="contact"),
    path("employer-dashboard/", views.employer_dashboard, name="employer_dashboard"),
    path("create/", views.create_job, name="create_job"),
    path("list/", views.job_list, name="job_list"),
    path("edit/<int:job_id>/", views.edit_job, name="edit_job"),
    path("delete/<int:job_id>/", views.delete_job, name="delete_job"),
    path("apply/<int:job_id>/", views.apply_job, name="apply_job"),
]