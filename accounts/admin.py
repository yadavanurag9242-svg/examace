from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, StudentProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone")