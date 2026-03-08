from django.db import models
from student.models import  timestamp
# Create your models here.

class Teacher(timestamp):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    def __str__(self):
        return f"{self.name}"

    
