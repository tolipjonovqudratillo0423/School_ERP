from django.db import models
from .user import User,Teacher,Student
from django.utils import timezone
from datetime import timedelta

class AttendanceChoices(models.TextChoices):
    PRESENT = 'present', 'Present'
    ABSENT = 'absent', 'Absent'
    
    
    
class SubmissionChoices(models.TextChoices):
    PENDING, COMPLETED, REJECTED = (
        ('pending', 'Pending review'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    )
    
    
    
class LangChoice(models.TextChoices):
    RUSSIAN, ENGLISH, UZBEK = (("russian","Russian"),("english","English"),("uzbek","Uzbek"))
    
    
    
class Subject(models.Model):
    
    name = models.CharField(max_length=100)
    language = models.CharField(max_length=100,
                                choices=LangChoice,
                                default=LangChoice.UZBEK)

    def __str__(self):
        return self.name

class Classes(models.Model):
    name = models.CharField(max_length=100)
    language = models.CharField(max_length=100,
                                choices=LangChoice,
                                default=LangChoice.UZBEK)
    
    def __str__(self):
        return self.name

    

class Lesson(models.Model):
    
    subject = models.ForeignKey(Subject,on_delete=models.CASCADE,
                                related_name='lessons')
    
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,
                                related_name='lessons')
    
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField(null=True,blank=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    duration = models.DurationField(default=timedelta(minutes = 45))
    class_name = models.ForeignKey(Classes,on_delete=models.CASCADE,related_name='lessons')


    def __str__(self):
        return self.subject.name
    
    
    
class Grade(models.Model):
    
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,
                               related_name='grades')
    
    student = models.ForeignKey(Student,on_delete=models.CASCADE,
                                related_name='grades')
    
    time = models.DateTimeField(auto_now_add=True)
    
    edited = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.student.first_name



class Assignment(models.Model):

    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,
                               related_name='assignments')
    
    title = models.TextField(blank=True)
    video = models.FileField(upload_to='assignment/',
                             blank = True,null=True)    
    
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    

class Submission(models.Model):

    assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE,
                                   related_name='submissions')
    
    student = models.ForeignKey(Student,on_delete=models.CASCADE,
                                related_name='submissions')
    
    text_answer = models.CharField(max_length=1000)
    file = models.FileField(upload_to='submission/',
                            blank=True,null=True)
    
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=SubmissionChoices,
                              default=SubmissionChoices.PENDING)


class Attendance(models.Model):
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,
                               related_name='attendance')
    
    status = models.CharField(max_length=100,choices=AttendanceChoices,
                              default=AttendanceChoices.PRESENT)

    
    
    
    


