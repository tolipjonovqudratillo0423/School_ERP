from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth import login,authenticate
from .forms import RegisterForm,LoginForm
from django.http import HttpResponse
from main.models import Teacher,Student
# Create your views here.

def Register(request):
    if request.method == 'POST':
        rg_form = RegisterForm(request.POST)

        if rg_form.is_valid():
            user = rg_form.save(commit=False)
            role = rg_form.cleaned_data['role']
            user.save()

            if role == 'teacher':
                Teacher.objects.create(user=user)
            elif role == 'student':
                Student.objects.create(user=user)

            login(request,user)
            return redirect('home')
        else:
            return render(request,'accounts/register.html',context={'form':rg_form})


    rg_form = RegisterForm()

    return render(request,'accounts/register.html',context={'form':rg_form})

def Login(request):
    if request.method == 'POST':
        lg_form = LoginForm(request=request,data=request.POST)

        if lg_form.is_valid():
            user = lg_form.get_user()
            print('not acceptible')
            login(request,user)
            return redirect('student_dashboard')
        else:
            print(lg_form.errors)
            return render(request,'accounts/login.html',context={'form':lg_form})

    print("not post")
    return render(request,'accounts/login.html')

    
