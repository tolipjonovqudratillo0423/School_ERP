from django.contrib import admin
from main.models import (Teacher,Student,User,
                         Lesson,Assignment,Submission,
                         Attendance,Subject,Grade,
                        )
# Register your models here.
admin.site.register([Teacher,Student,User,
                     Lesson,Assignment,Submission,
                     Attendance,Subject,Grade,
                    ])
