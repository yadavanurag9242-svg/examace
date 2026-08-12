from django.contrib import admin
from .models import MockTest, MockTestQuestion


@admin.register(MockTest)
class MockTestAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "exam_category",
        "duration",
        "total_questions",
        "is_active",
    )

    list_filter = (
        "exam_category",
        "is_active",
    )

    search_fields = (
        "title",
    )


@admin.register(MockTestQuestion)
class MockTestQuestionAdmin(admin.ModelAdmin):

    list_display = (
        "mock_test",
        "question",
        "order",
    )

    list_filter = (
        "mock_test",
    )

    ordering = (
        "mock_test",
        "order",
    )