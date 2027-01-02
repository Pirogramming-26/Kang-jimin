# accounts/forms.py

from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UsernameField
from .models import User


class SignupForm(UserCreationForm):
    nickname = forms.CharField(label='닉네임', max_length=20)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'nickname')
        labels = {'username': '아이디'}
        error_messages = {
            'username': {
                'unique': '이미 사용 중인 아이디입니다.',
                'invalid': '아이디에는 문자, 숫자, @, ., +, -, _만 사용할 수 있습니다.',
            },
        }


class LoginForm(AuthenticationForm):
    username = UsernameField(label='아이디', widget=forms.TextInput(attrs={'autofocus': True}))
    error_messages = {
        **AuthenticationForm.error_messages,
        'invalid_login': '아이디와 비밀번호를 확인해 주세요. 대소문자를 구분합니다.',
    }
