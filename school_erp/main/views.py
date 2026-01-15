from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.views import View
from .models import *


def redirector(request):
    return redirect('login')



class TeacherDashboardView(View):

    def get(self,request):
        user = request.user
        
        if not hasattr(request.user, 'teacher'):
            return redirect('login')
        
        if not user.role == RoleChoice.TEACHER:
            return redirect('student_dashboard')
        
        teacher = user.teacher
        lessons = teacher.lessons.all()
        assignments = Assignment.objects.filter(lesson__teacher=teacher)

        data = {
            'assignments':assignments,
            'lessons':lessons,
            'lesson_count':lessons.count(),
            'assignments_count':assignments.count(),
            'upcoming_lessons':lessons
        }

        return render(request,'main/teacher_dashboard/index.html',context=data)



class TeacherLessonView(View):
    
    def get(self,request):
        user = request.user
        teacher = user.teacher
        
        lesson = teacher.lessons
        return render(request,'main/teacher_dashboard/lessons.html')



class StudentDashboardView(View):
    
    def get(self,request):
        
        data = {
            'lessons':Lesson,
        }

        return render(request,'main/student_dashboard/index.html')