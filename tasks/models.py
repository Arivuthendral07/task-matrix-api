from django.db import models

# Create your models here.
class Task(models.Model):
    title=models.CharField(max_length=255)
    description=models.TextField(blank=True)
    is_urgent=models.BooleanField(default=False)
    is_important=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    @property
    def matrix_action(self):
        if self.is_important and self.is_urgent:
            return "DO IT NOW"
        elif self.is_important and not self.is_urgent:
            return "SCHEDULE IT"
        elif not self.is_important and self.is_urgent:
            return "DELEGATE IT"
        else:
            return "ELIMINATE IT"

