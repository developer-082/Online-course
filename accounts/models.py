from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        TEACHER = 'teacher', "O'qituvchi"
        STUDENT = 'student', "O'quvchi"
    role = models.CharField(
        max_length=12,
        choices=Role.choices,
        default = Role.STUDENT
    )
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
