from django.db import models

# Create your models here.
class user(models.Model):
    name=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Admin(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Guest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)