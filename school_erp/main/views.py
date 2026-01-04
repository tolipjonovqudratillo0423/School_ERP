from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import *

def Dashboard(request):
    if request.method == "GET":

        return render(request,'main/dashboard/index.html')
    

def redirector(request):
    return redirect('dashboard')