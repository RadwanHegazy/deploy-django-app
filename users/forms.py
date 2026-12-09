from django.contrib.auth.forms import UserCreationForm
from django import forms
from users.models import User


class EmployeeRegisterForm (UserCreationForm) : 

    class Meta:
        model = User
        fields = [
            'full_name',
            'email',
            'job_title',
            'salary',
            'picture',
            'phone_number',
            'password1',
            'password2',
        ]