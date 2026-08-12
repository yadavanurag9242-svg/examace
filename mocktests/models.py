from django.db import models
from exams.models import ExamCategory
from questions.models import Question


class MockTest(models.Model):

    title = models.CharField(max_length=200)

    exam_category = models.ForeignKey(
        ExamCategory,
        on_delete=models.CASCADE,
        related_name="mock_tests"
    )

    duration = models.PositiveIntegerField(
        help_text="Duration in Minutes"
    )

    total_marks = models.PositiveIntegerField(default=0)

    total_questions = models.PositiveIntegerField(default=0)

    negative_marking = models.BooleanField(default=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class MockTestQuestion(models.Model):

    mock_test = models.ForeignKey(
        MockTest,
        on_delete=models.CASCADE,
        related_name="test_questions"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    order = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.mock_test.title} - Q{self.order}"