from django.db import models
from django.contrib.auth.models import User
class Task(models.Model):
    title=models.CharField(max_length=100)
    is_done=models.BooleanField(default=False)
    description=models.TextField(blank=True,default='')
    user=models.ForeignKey(User,null=True,on_delete=models.CASCADE)
    def __str__(self):
        return self.title

# Create your models here.
