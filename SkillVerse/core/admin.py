from django.contrib import admin
from .models import UserProfile, Skill, Job, Application, HighBudgetJob, ActivityLog


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("id", "name",)
    search_fields = ("name",)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone_number",)
    list_filter = ("skills",)
    search_fields = ("user__username", "phone_number",)


class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'client', 'budget', 'created_at']
    search_fields = ['title', 'client__username']
    list_filter = ['created_at']


class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['job', 'freelancer', 'applied_at']
    search_fields = ['job__title', 'freelancer__user__username']
    list_filter = ['applied_at']


@admin.register(HighBudgetJob)
class HighBudgetJobAdmin(admin.ModelAdmin):
    list_display = ['title', 'budget']

    def get_queryset(self, request):
        return HighBudgetJob.get_high_budget()


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'content_type', 'object_id', 'timestamp')
    list_filter = ('user', 'content_type', 'timestamp')
    search_fields = ('action',)


admin.site.register(Job, JobAdmin)
admin.site.register(Application, ApplicationAdmin)
