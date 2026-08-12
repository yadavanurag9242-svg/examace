from django.contrib import admin
from .models import Question, Option


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "subject",
        "difficulty",
        "marks",
        "is_active",
    )

    list_filter = (
        "subject",
        "difficulty",
        "is_active",
    )

    search_fields = (
        "question_text",
    )


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "question",
        "option_text",
        "is_correct",
    )

    list_filter = (
        "is_correct",
    )

    search_fields = (
        "option_text",
    )