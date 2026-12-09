from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # User registration and authentication
    path("register/", views.register, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login"
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="home"),
        name="logout"
    ),

    # Dashboard
    path("dashboard/", views.dashboard, name="dashboard"),

    # Job management
    path("jobs/", views.job_list, name="job_list"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    path("jobs/post/", views.job_create, name="job_create"),
    path("jobs/<int:pk>/edit/", views.job_edit, name="job_edit"),
    path("jobs/<int:pk>/delete/", views.job_delete, name="job_delete"),

    # Job applications
    path("jobs/<int:pk>/apply/", views.apply_job, name="apply_job"),
    path(
        "applications/<int:pk>/status/",
        views.update_application_status,
        name="update_application_status"
    ),
]