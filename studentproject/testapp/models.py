from django.db import models

# Create your models here.

class Student(models.Model):
    rno=models.IntegerField()
    name=models.CharField(max_length=50)
    per=models.IntegerField()


