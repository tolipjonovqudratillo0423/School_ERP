from django import forms
from django.core.exceptions import ValidationError

from main.models import Lesson 

class CreateLessonForm(forms.ModelForm):
    
    has_homework = forms.CharField(widget=forms.HiddenInput(),required=False)
    require_attendance = forms.CharField(widget=forms.HiddenInput(),required=False)
    send_notification = forms.CharField(widget=forms.HiddenInput(),required=False)
    
    class Meta:
        model = Lesson
        fields = ['title','description','date','start_time','end_time','duration','class_name']

    def clean(self):
        cleaned_data = super().clean()
        has_homework = cleaned_data.get('has_homework')
        require_attendance = cleaned_data.get('require_attendance')
        send_notification = cleaned_data.get('send_notification')

        if has_homework == 'on':
            cleaned_data['has_homework'] = True
        else:
            cleaned_data['has_homework'] = False

        if require_attendance == 'on':
            cleaned_data['require_attendance'] = True
        else:
            cleaned_data['require_attendance'] = False

        if send_notification == 'on':
            cleaned_data['send_notification'] = True
        else:
            cleaned_data['send_notification'] = False

        return cleaned_data
    