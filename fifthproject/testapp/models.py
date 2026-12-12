from django.db import models

# Create your models here.

class Personal(models.Model):
    pno=models.IntegerField()
    pname=models.CharField(50)
    paddress=models.CharField(50)

