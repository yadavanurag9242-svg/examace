from django.db import models
from accounts.models import User
from mocktests.models import MockTest
from questions.models import Question, Option


class UserAttempt(models.Model):

    STATUS_CHOICES = (
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    mock_test = models.ForeignKey(
        MockTest,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    start_time = models.DateTimeField(auto_now_add=True)

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    score = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="IN_PROGRESS"
    )

    def __str__(self):
        return f"{self.user.username} - {self.mock_test.title}"


class UserAnswer(models.Model):

    attempt = models.ForeignKey(
        UserAttempt,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    selected_option = models.ForeignKey(
        Option,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    is_correct = models.BooleanField(default=False)

    answered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.attempt.user.username} - Q{self.question.id}"

class Result(models.Model):

    attempt = models.OneToOneField(
        UserAttempt,
        on_delete=models.CASCADE,
        related_name="result"
    )

    total_questions = models.PositiveIntegerField()

    attempted_questions = models.PositiveIntegerField()

    correct_answers = models.PositiveIntegerField()

    wrong_answers = models.PositiveIntegerField()

    skipped_questions = models.PositiveIntegerField()

    total_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Result - {self.attempt.user.username}"