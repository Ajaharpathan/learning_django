from django.db import models

# Create your models here.

class Family(models.Model):
    fno=models.IntegerField()
    fname=models.CharField(50)
    faddress=models.CharField(50)
    