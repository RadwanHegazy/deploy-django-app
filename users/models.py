from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class CustomUserManager (BaseUserManager):

    def create_user(self, password, **kwargs) : 
        user = self.model(**kwargs)
        user.set_password(password)
        user.save()
        return user


    def create_superuser(self, **kwargs) :
        kwargs['is_staff'] = True
        kwargs['is_superuser'] = True
        kwargs['role'] = User.RoleChoices.ADMIN
        return self.create_user(**kwargs)

class User (AbstractUser) : 
    objects = CustomUserManager()

    username = None
    # groups = None
    # user_permissions = None
    first_name = None
    last_name = None

    email = models.EmailField(
        unique=True,
        db_index=True
    )

    full_name = models.CharField(max_length=225)

    picture = models.ImageField(
        upload_to='user-pics/',
        null=True,
        blank=True
    )

    salary = models.IntegerField(null=True, blank=True)

    class RoleChoices (models.TextChoices) : 
        ADMIN = "ADMIN", "Admin"
        EMPLOYEE = "EMPLOYEE", "Employee"

    role = models.CharField(
        max_length=10,
        choices=RoleChoices,
        null=True,
        blank=True
    )

    job_title = models.CharField(max_length=225, null=True, blank=True)
    total_accepted_tasks = models.IntegerField(default=0)
    phone_number = models.IntegerField()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [
        'full_name',
        'phone_number'
    ]


