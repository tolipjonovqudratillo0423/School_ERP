from django.urls import path
from .views import redirector,Dashboard


urlpatterns = [
    path('',redirector),
    path('dashboard/',Dashboard,name='dashboard')
]