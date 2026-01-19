from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View


from main.forms import CreateLessonForm
from main.models import RoleChoice,Assignment,Subject,Classes,Lesson


def redirector(request):
    return redirect('login')

def not_accepted_page(request,message:str = None):
    return render(request,'main/parts/errors/not_accepted_page.html',context={'message':message})


@method_decorator(login_required(login_url='login'),name='dispatch')
class TeacherDashboardView(View):

    def get(self,request):
        user = request.user
        
        if not hasattr(request.user, 'teacher'):
            return not_accepted_page(request,)
        
        if not user.role == RoleChoice.TEACHER:
            return not_accepted_page(request,message="Sorry, This page only for teachers. For stanger we are unwelcome")
        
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


@method_decorator(login_required(login_url='login'),name='dispatch')
class TeacherLessonView(View):
    
    def get(self,request):
        user = request.user
        
        if not hasattr(request.user, 'teacher'):
            return not_accepted_page(request,)
        
        if not user.role == RoleChoice.TEACHER:
            return not_accepted_page(request,message="Sorry, This page only for teachers. For stanger we are unwelcome")
        
        teacher = user.teacher
        
        lesson = teacher.lessons
        return render(request,'main/teacher_dashboard/lessons.html')

@method_decorator(login_required(login_url='login'),name='dispatch')
class PostLessonView(View):
    
    def get(self,request):
        user = request.user
        if not hasattr(request.user, 'teacher'):
            return not_accepted_page(request,)
        
        if not user.role == RoleChoice.TEACHER:
            return not_accepted_page(request,message="Sorry, This page only for teachers. For stanger we are unwelcome")
        
        return render(request,'main/teacher_dashboard/CRUD/create_lesson.html',context={'subject':Subject.objects.all(),
                                                                                         'classes':Classes.objects.all()})

            

    def post(self,request):
        if request.method == 'POST':
            
            user = request.user
            
            if not hasattr(request.user, 'teacher'):
                return not_accepted_page(request,)
        
            if not user.role == RoleChoice.TEACHER:
                return not_accepted_page(request,message="Sorry, This page only for teachers. For stanger we are unwelcome")
        
            cr_lesson = CreateLessonForm(data = request.POST)
            
            if cr_lesson.is_valid():
                print('true')
                
            return redirect('teacher_lesson')
        
        return render(request,'main/teachers_dashboard/CRUD/create_lesson.html',context={'subject':Subject.objects.all(),
                                                                                         'classes':Classes.objects.all()})

            
@method_decorator(login_required(login_url='login'),name='dispatch')
class StudentDashboardView(View):
    
    def get(self,request):
        
        data = {
            'lessons':Lesson,
        }

        return render(request,'main/student_dashboard/index.html')