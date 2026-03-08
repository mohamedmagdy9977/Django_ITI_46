from django.db import models
from student.models import Student, timestamp
from teacher.models import Teacher
# Create your models here.

class Course(timestamp):
    code = models.CharField(max_length=10)
    title = models.CharField(max_length=100)
    description = models.TextField()
    students = models.ManyToManyField(Student, related_name='courses')
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,related_name="courses")
    course_img = models.ImageField(upload_to='course_images/', null=True, blank=True)
    def __str__(self):
        return f"{self.title}({self.code})"

    
