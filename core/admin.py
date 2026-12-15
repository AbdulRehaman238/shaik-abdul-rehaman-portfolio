from django.contrib import admin
from .models import Profile, Skill, Project, Experience, Education, Testimonial, ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "email", "updated_at")
    def has_add_permission(self, request):
        return not Profile.objects.exists()
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "sort_order")
    list_editable = ("proficiency", "sort_order")
    search_fields = ("name", "category")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "year", "featured", "sort_order")
    list_editable = ("featured", "sort_order")
    list_filter = ("featured", "category", "year")
    search_fields = ("title", "summary")

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "period", "sort_order")
    search_fields = ("role", "organization")

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "period", "sort_order")

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("person", "designation", "sort_order")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
