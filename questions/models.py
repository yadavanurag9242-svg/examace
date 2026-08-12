from django.db import models
from exams.models import Subject


class Question(models.Model):

    DIFFICULTY_LEVEL = (
        ("Easy", "Easy"),
        ("Medium", "Medium"),
        ("Hard", "Hard"),
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_text = models.TextField()

    question_image = models.ImageField(
        upload_to="questions/",
        blank=True,
        null=True
    )

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_LEVEL,
        default="Easy"
    )

    marks = models.PositiveIntegerField(default=1)

    negative_marks = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=0.25
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question_text[:50]

class Option(models.Model):

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options"
    )

    option_text = models.CharField(max_length=255)

    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.option_text