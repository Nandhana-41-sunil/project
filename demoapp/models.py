from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    userType = models.CharField(blank=True,max_length=10)
    age = models.IntegerField()
    adress = models.TextField()
    place = models.CharField(max_length=50)
    number = models.CharField(max_length=15)
    image = models.FileField(blank=True)

class DRregistration(models.Model):
    dateofbirth = models.DateField()
    name = models.CharField(max_length=15,null=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    adress = models.TextField()
    number = models.CharField(max_length=15)
    place = models.CharField(max_length=45)
    department = models.CharField(max_length=30)
    procedure = models.CharField(max_length=100)

class Product(models.Model):
    name = models.CharField(max_length=15)
    price =models.CharField(max_length=10)
    size = models.CharField(max_length=10)
    color = models.CharField(max_length=10)
    ram = models.CharField(max_length=10)
    modelnumber = models.CharField(max_length=25)
    simtype = models.CharField(max_length=20)
    rating = models.CharField(max_length=8)
    image = models.FileField()

class Vlog(models.Model):
    image = models.FileField()
    location = models.CharField(max_length=30)
    content = models.CharField(max_length=100)
    linktouser = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    dateandtime = models.DateTimeField(auto_now = True)
class blog(models.Model):
    location=models.CharField(max_length=30)
    content = models.CharField(max_length=100)
    linktouser = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    dateandtime = models.DateTimeField(auto_now = True)
class Comment(models.Model):
    linktovlog=models.ForeignKey(Vlog,on_delete=models.CASCADE,null=True)
    linktouser = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    dateandtime = models.DateTimeField(auto_now = True)
    comment = models.CharField(max_length=500)

class Blogcomments(models.Model):
    linktoblog=models.ForeignKey(blog,on_delete=models.CASCADE)
    linktouser = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    dateandtime = models.DateTimeField(auto_now = True)
    comment = models.CharField(max_length=500)