from django.db import models
from .user import User,Teacher,Student
from django.utils import timezone


class StatusChoices(models.TextChoices):
    PENDING, COMPLETED, REJECTED = (
        ('pending', 'Pending review'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    )
class Status2Choices(models.TextChoices):
    PENDING, COMPLETED, REJECTED = (
        ('pending', 'Pending review'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    )


class LangChoice(models.TextChoices):
    RUSSIAN, ENGLISH, UZBEK = (("russian","Russian"),("english","English"),("uzbek","Uzbek"))

class Subject(models.Model):
    name = models.CharField(max_length=100)
    language = models.CharField(max_length=100,choices=LangChoice,default=LangChoice.UZBEK)



class Lesson(models.Model):
    subject = models.ForeignKey(Subject,on_delete=models.CASCADE,related_name='lessons')
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,related_name='lessons')
    time = models.DateTimeField()
    class_name = models.CharField(max_length=100)

    def __str__(self):
        return self.subject.name
    
class Grade(models.Model):
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,related_name='grades')
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,related_name='grades')
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name='trades')
    time = models.DateTimeField(auto_now_add=True)
    edited = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.student.first_name


class Assignment(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending review'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]

    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,related_name='assignment')
    title = models.CharField(max_length=100)    
    description = models.TextField()
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self,*args,**kwargs):
        self.deadline = timezone.now()+timezone.timedelta.days(2)
        super().save(*args,**kwargs)


class Submission(models.Model):

    
    assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE,related_name='Submission')
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name='Submission')
    text_answer = models.CharField(max_length=1000)
    file = models.FileField(upload_to='submission/')
    subbmitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=StatusChoices, default=StatusChoices.PENDING)


class Attendance(models.Model):
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,related_name='attendance')
    student =models.ForeignKey(Student,on_delete=models.CASCADE,related_name='attendance')
    status = models.CharField()

    
    
    
    


