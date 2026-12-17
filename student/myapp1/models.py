from django.db import models

# Create your models here.
class reg(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    contact=models.CharField(max_length=10)
    city=models.CharField(max_length=15,default="pune")

class emp(models.Model):
    email=models.CharField(max_length=20)
    photo=models.FileField(upload_to='images')
    description = models.TextField()

class student(models.Model):
    fullname=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    password=models.CharField(max_length=10)
    contact=models.CharField(max_length=10)
    gender=models.CharField(max_length=10)
    city=models.CharField(max_length=15)
    course=models.CharField(max_length=20)


    