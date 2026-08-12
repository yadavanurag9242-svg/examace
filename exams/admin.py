from django.contrib import admin
from .models import ExamCategory
from .models import ExamCategory, Subject


@admin.register(ExamCategory)
class ExamCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "exam_category")
    list_filter = ("exam_category",)
    search_fields = ("name",)
