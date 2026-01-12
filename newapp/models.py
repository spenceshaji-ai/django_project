from django.db import models

# Create your models here.
class courseregister(models.Model):
    coursename=models.CharField(max_length=30)
    courseshortname=models.CharField(max_length=30)
    coursetype=models.CharField(max_length=30)

class Batchregister(models.Model):
    batchname=models.CharField(max_length=30)
    batchdescription=models.CharField(max_length=30)

class departmentregister(models.Model):
    departmentname=models.CharField(max_length=30)
    departmentdescrption=models.CharField(max_length=30)

class Subjectregister(models.Model):
    subjectname=models.CharField(max_length=30)
    subjectdescription=models.CharField(max_length=30)
    subjectcode=models.CharField(max_length=30)

class book(models.Model):
    isbn=models.CharField(max_length=13)
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)
    edition=models.CharField(max_length=20)
    subject=models.ForeignKey(Subjectregister,on_delete=models.CASCADE)


class facultydepartment(models.Model):
    facultyname=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    dateofbirth=models.DateField()
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    emailid=models.CharField(max_length=50)
    dateofregistration = models.DateField(auto_now_add=True)
    department=models.ForeignKey(departmentregister,on_delete=models.CASCADE)
    qualification=models.CharField(max_length=50)

    
class studentregister(models.Model):
    studentcode=models.CharField(max_length=100)
    course=models.ForeignKey(courseregister,on_delete=models.CASCADE)
    batch=models.ForeignKey(Batchregister,on_delete=models.CASCADE)
    gender=models.CharField(max_length=100)
    contact=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
