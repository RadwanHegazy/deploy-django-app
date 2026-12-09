from django.contrib import admin
from .models import User
from django.contrib.auth.models import Group

admin.site.unregister(Group)


@admin.register(User)
class UserAdmin (admin.ModelAdmin) : 
    list_display = [
        'full_name',
        'email',
        'role',
        'job_title',
        'salary',
        'total_accepted_tasks',
        'phone_number',
    ]
    
    search_fields = [
        'full_name',
        'email',
        'phone_number'
    ]

    list_filter = [
        'role',
        'job_title'
    ]