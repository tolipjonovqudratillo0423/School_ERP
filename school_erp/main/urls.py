from django.urls import path
from .views import redirector,TeacherDashboardView,StudentDashboardView


urlpatterns = [
    path('',redirector),
    path('teacher/dashboard/',TeacherDashboardView.as_view(),name='teacher_dashboard'),
    path('student/dashboard/',StudentDashboardView.as_view(),name='student_dashboard')
]