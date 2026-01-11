from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.views import View
from .models import *


def redirector(request):
    return redirect('login')


class TeacherDashboardView(View):

    def get(self,request):

        return render(request,'main/dashboard/index.html')



class StudentDashboardView(View):
    
    def get(self,request):
        
        data = {
            'lessons':Lesson,
        }

        return render(request,'main/student_dashboard/index.html')