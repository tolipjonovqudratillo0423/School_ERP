from django.db.models.signals import post_save
from django.dispatch import receiver
from school_erp.settings import AUTH_USER_MODEL

from .models import Teacher,Student

User = AUTH_USER_MODEL

@receiver(post_save,sender=User)
def create_user_profile(sender,instance,created,**kwargs):
    if not created:
        return
    if instance.role == 'teacher':
        Teacher.objects.get_or_create(user=instance)

    elif instance.role == 'student':
        Student.objects.get_or_create(user=instance)
