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
        lg_form = LoginForm(request.POST)

        if lg_form.is_valid():
            user = authenticate(request,username=lg_form.cleaned_data['username'],password=lg_form.cleaned_data['password'])
            if user:
                login(request,user)
                return redirect('home')
        else:
            return render(request,'accounts/login.html',context=lg_form.errors)

    print("not post")
    return render(request,'accounts/login.html')

    
