from django.db import models
from accounts.models import CustomUser

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=100)
    students = models.ManyToManyField(CustomUser, through='Enrollment', related_name='enrolled_courses')
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='created_courses')
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title}"

class Enrollment(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='enrollment')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollment')
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - '{self.course}'ga {self.date_joined} da qo'shildi."
    
    class Meta:
        unique_together = ('student', 'course')
