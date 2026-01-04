from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import get_user_model
from django import forms
from django.core.exceptions import ValidationError

class RegisterForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=(
            ('student','Student'),
            ('teacher','Teacher')
        )
    )
    class Meta:
        model = get_user_model()
        fields = ['username','password1','password2','role']


class LoginForm(AuthenticationForm):
    pass
    
      
   