from django.db import models


class ExamCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Subject(models.Model):
    exam_category = models.ForeignKey(
        ExamCategory,
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.exam_category.name} - {self.name}"