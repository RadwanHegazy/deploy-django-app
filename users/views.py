from django.shortcuts import render, redirect
from .forms import EmployeeRegisterForm
from django.contrib import messages
from users.models import User
from django.contrib.auth.decorators import login_required

def register (request) : 
    form = EmployeeRegisterForm()
    context = {
        'form' : form
    }

    if request.method == "POST" : 
        form = EmployeeRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            user.role = User.RoleChoices.EMPLOYEE
            user.save()
            messages.success(request,"User Created Successfully You Can Login Now !")
            return redirect('login')
        else:
            messages.error(request,'Invalid Data')

    return render(request, 'register.html', context)


@login_required
def profile (request) : 
    return render(request, 'profile.html')