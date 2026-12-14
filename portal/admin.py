from django.contrib import admin
from django.contrib.auth import get_user_model
from django.template.response import TemplateResponse

from .models import UserProfile, Job, Application


User = get_user_model()


# =====================================
# CUSTOM CAREERCONNECT ADMIN SITE
# =====================================

class CareerConnectAdminSite(admin.AdminSite):

    site_header = "CareerConnect Administration"
    site_title = "CareerConnect Admin"
    index_title = "Platform Management Dashboard"
    index_template = "admin/index.html"

    def index(self, request, extra_context=None):

        context = {
            **self.each_context(request),

            "title": self.index_title,
            "subtitle": None,

            "app_list": self.get_app_list(request),

            # =================================
            # DASHBOARD STATISTICS
            # =================================

            "total_users": User.objects.count(),

            "total_applicants": UserProfile.objects.filter(
                role="applicant"
            ).count(),

            "total_employers": UserProfile.objects.filter(
                role="employer"
            ).count(),

            "total_jobs": Job.objects.count(),

            "open_jobs": Job.objects.filter(
                is_open=True
            ).count(),

            "total_applications": Application.objects.count(),

            # =================================
            # APPLICATION STATUS ANALYTICS
            # =================================

            "submitted_count": Application.objects.filter(
                status="Submitted"
            ).count(),

            "review_count": Application.objects.filter(
                status="Under Review"
            ).count(),

            "shortlisted_count": Application.objects.filter(
                status="Shortlisted"
            ).count(),

            "rejected_count": Application.objects.filter(
                status="Not Selected"
            ).count(),
        }

        if extra_context:
            context.update(extra_context)

        request.current_app = self.name

        return TemplateResponse(
            request,
            self.index_template,
            context,
        )


# =====================================
# CREATE CUSTOM ADMIN SITE
# =====================================

admin_site = CareerConnectAdminSite(name="admin")


# =====================================
# USER PROFILE ADMIN
# =====================================

@admin.register(UserProfile, site=admin_site)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "user_email",
        "role",
    )

    list_filter = ("role",)

    search_fields = (
        "user__username",
        "user__email",
    )

    list_per_page = 20
    ordering = ("user__username",)

    @admin.display(description="Email")
    def user_email(self, obj):
        return obj.user.email


# =====================================
# JOB ADMIN
# =====================================

@admin.register(Job, site=admin_site)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "company_name",
        "location",
        "job_type",
        "employer",
        "is_open",
        "created_at",
    )

    list_filter = (
        "job_type",
        "is_open",
        "created_at",
    )

    search_fields = (
        "title",
        "company_name",
        "location",
        "employer__username",
    )

    list_editable = ("is_open",)

    list_per_page = 20

    list_select_related = ("employer",)

    date_hierarchy = "created_at"
    ordering = ("-created_at",)

    readonly_fields = ("created_at",)


# =====================================
# APPLICATION ADMIN
# =====================================

@admin.register(Application, site=admin_site)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "job",
        "applicant",
        "applicant_email",
        "status",
        "applied_at",
        "resume_available",
    )

    list_filter = (
        "status",
        "applied_at",
    )

    search_fields = (
        "job__title",
        "applicant__username",
        "applicant__email",
    )

    list_per_page = 20

    list_select_related = (
        "job",
        "applicant",
    )

    date_hierarchy = "applied_at"
    ordering = ("-applied_at",)

    readonly_fields = ("applied_at",)

    @admin.display(description="Applicant Email")
    def applicant_email(self, obj):
        return obj.applicant.email

    @admin.display(
        description="Resume Available",
        boolean=True
    )
    def resume_available(self, obj):
        return bool(obj.resume)