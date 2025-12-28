from django.db import models
from course.models import Course
from django.contrib.auth import get_user_model
from django.core.validators import FileExtensionValidator

import re

User = get_user_model()

# Create your models here.
class Lesson(models.Model):
    title = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_lessons')
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField()    
    video_url = models.URLField(max_length=500, null=True, blank=True, help_text="Youtube linkini kiriting.")

    def __str__(self):
        return f"Lesson '{self.title}'"

    @property
    def embed_video_url(self):
        if not self.video_url:
            return ""

        pattern = r"(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^\"&?\/\s]{11})"
        match = re.search(pattern, self.video_url)
        
        if match:
            video_id = match.group(1)
            return f"https://www.youtube.com/embed/{video_id}"
        
        return self.video_url