from django.db import models 
from django.contrib.auth.models import AbstractUser

class RoleChoice(models.TextChoices):
    STUDENT, TEACHER, STRANGER = (('student',"Student"),('teacher',"Teacher"),('stranger',"stranger"))


class User(AbstractUser):
    role = models.CharField(choices=RoleChoice,default=RoleChoice.STRANGER,max_length=20)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now = True)
    auth_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class Teacher(models.Model):
    user = models.OneToOneField(User,related_name='teacher',on_delete=models.CASCADE)
    address = models.CharField(max_length=100,null = True,blank=True)
    experience = models.CharField(max_length=100,null=True,blank=True)
    last_job = models.CharField(max_length=100,null=True,blank=True)
    salary = models.IntegerField(null=True,blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now = True)
    auth_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


class Student(models.Model):
    user = models.OneToOneField(User,related_name='student', on_delete=models.CASCADE)
    school = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now = True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
