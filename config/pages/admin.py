from django.contrib import admin
from .models import Course, UserSchedule

admin.site.register(Course)


@admin.register(UserSchedule)
class UserScheduleAdmin(admin.ModelAdmin):
    list_display = ("user", "updated_at")
    search_fields = ("user__username",)
    readonly_fields = ("updated_at",)