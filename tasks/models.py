from django.db import models
from users.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save

class Task (models.Model) : 
    employee = models.ForeignKey(
        User,
        related_name='employee_task',
        on_delete=models.CASCADE
    )

    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class TaskStatusChoices (models.TextChoices) : 
        PENDING = "PENDING", "Pending"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        REVIEW = "REVIEW", "Review"
        REJECT = "REJECT", "Reject"
        ACCEPT = "ACCEPT", "Accept"

    status = models.CharField(
        choices=TaskStatusChoices,
        default=TaskStatusChoices.PENDING,
        max_length=30
    )

    reject_reason = models.TextField(null=True, blank=True)


@receiver(post_save, sender=Task)
def update_employee_accepted_tasks(created, instance : Task, **kwargs) : 
    if created:
        return

    if instance.status == Task.TaskStatusChoices.ACCEPT:
        employee = instance.employee
        employee.total_accepted_tasks += 1
        employee.save()