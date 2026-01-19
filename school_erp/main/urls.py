from django.urls import path
from .views import redirector,not_accepted_page,TeacherDashboardView,StudentDashboardView,TeacherLessonView,PostLessonView


urlpatterns = [
    path('',redirector),
    path('error/not_accepted/', not_accepted_page, name='not_accepted_page'),
    path('teacher/dashboard/',TeacherDashboardView.as_view(),name='teacher_dashboard'),
    path('teacher/dashboard/lesson/',TeacherLessonView.as_view(),name='teacher_lesson'),
    path('teacher/dashboard/lesson/create/',PostLessonView.as_view(),name='create_lesson'),
    path('student/dashboard/',StudentDashboardView.as_view(),name='student_dashboard')
    
]