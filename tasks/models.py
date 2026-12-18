from django.db import models

class Task(models.Model):
    title=models.CharField(max_length=100)
    is_done=models.BooleanField(default=False)
    description=models.TextField(blank=True,default='')

    def __str__(self):
        return self.title

# Create your models here.
