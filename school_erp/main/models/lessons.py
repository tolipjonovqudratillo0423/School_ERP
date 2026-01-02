from django.db import models
from .user import User,Teacher,Student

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
    


