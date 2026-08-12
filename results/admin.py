from django.contrib import admin
from .models import UserAttempt, UserAnswer

from .models import UserAttempt, UserAnswer, Result


@admin.register(UserAttempt)
class UserAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "mock_test",
        "score",
        "status",
        "start_time",
    )


@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):
    list_display = (
        "attempt",
        "question",
        "selected_option",
        "is_correct",
    )



@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):

    list_display = (
        "attempt",
        "correct_answers",
        "wrong_answers",
        "percentage",
        "total_marks",
    )