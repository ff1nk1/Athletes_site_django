import string

from captcha.fields import CaptchaField
from django import forms
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from django.utils.text import slugify

from .models import translit
from .user_validators import RussianValidator
from .models import Categories, FavExercise, Athletes
import random


#Этот класс будет создавать формы автоматически, основываясь на полях моделей
#атрбитуты класса следует называть так же, как они названы в моделях!!!


class AddPostForm(forms.ModelForm):
    cat = forms.ModelChoiceField(queryset=Categories.objects.all(),label='Категория',empty_label='Категория не задана')#будет окошко с выбором любой категории
    fav_ex = forms.ModelChoiceField(queryset=FavExercise.objects.all(),required=False,  label='Любимое упражнение',empty_label='Нет любимого упражения')

    class Meta:
        model = Athletes
        fields = ['fio','context','photo','is_published','cat','fav_ex','tags']
        widgets = {
            'context' : forms.Textarea(attrs={'cols': 50, 'rows': 5}),
        }

class UploadFileForm(forms.Form):
    file = forms.FileField(label="Файл")

class ContactForm(forms.Form):
    name = forms.CharField(label='Имя', widget=forms.TextInput(attrs={'class': 'form-input'}))
    email = forms.CharField(required=False, label='E-mail',
                            widget=forms.TextInput(attrs={'class': 'form-input'}))
    content = forms.CharField(label='Комментарий', widget=forms.Textarea(attrs={'cols': 60, 'rows': 10}))

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super(ContactForm, self).__init__(*args, **kwargs)
        if user and user.is_authenticated:
            self.fields['name'].initial = user.username
            self.fields['name'].widget.attrs['readonly'] = True
            self.fields['email'].initial = user.email
            self.fields['email'].widget.attrs['readonly'] = True
            self.fields['captcha'] = CaptchaField()