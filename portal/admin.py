from django.contrib import admin
from .models import UserProfile, Job, Application


# Admin panel branding
admin.site.site_header = "CareerConnect Administration"
admin.site.site_title = "CareerConnect Admin"
admin.site.index_title = "Dashboard Management"


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role")
    list_filter = ("role",)
    search_fields = ("user__username", "user__email")
    list_per_page = 20
    ordering = ("user__username",)


@admin.register(Job)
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
    list_filter = ("job_type", "is_open", "created_at")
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


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "job",
        "applicant",
        "status",
        "applied_at",
    )
    list_filter = ("status", "applied_at")
    search_fields = (
        "job__title",
        "applicant__username",
        "applicant__email",
    )
    list_per_page = 20
    list_select_related = ("job", "applicant")
    date_hierarchy = "applied_at"
    ordering = ("-applied_at",)