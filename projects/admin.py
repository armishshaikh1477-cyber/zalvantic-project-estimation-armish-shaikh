from django.contrib import admin

# Register
from django.contrib import admin
from .models import Project, Actual


class ActualInline(admin.TabularInline):
    model = Actual
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "estimated_low",
        "estimated_high",
        "model_version",
        "created_at",
    )
    search_fields = ("name",)
    inlines = [ActualInline]


@admin.register(Actual)
class ActualAdmin(admin.ModelAdmin):
    list_display = ("project", "effort_weeks", "recorded_at")
    list_filter = ("recorded_at",)
    search_fields = ("project__name",)
 
