from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Task
from django.contrib import messages


@login_required
def home (request) : 
    tasks = Task.objects.filter(
        employee = request.user
    )

    search = request.GET.get('search', None)
    status = request.GET.get('status', None)

    if search:
        tasks = tasks.filter(
            body__icontains=search
        )

    if status:
        tasks = tasks.filter(
            status=status
        )

    context = {
        'tasks' : tasks
    }

    return render(request, 'home.html', context)

@login_required
def mark_task_to_in_progress(request, task_id) :
    task = get_object_or_404(
        Task,
        id = task_id,
        employee = request.user,
    )

    task.status = Task.TaskStatusChoices.IN_PROGRESS
    task.save()
    messages.success(request, "Task Status Has Been Changed To In Progress!")
    return redirect('home')


@login_required
def mark_task_to_in_review(request, task_id) :
    task = get_object_or_404(
        Task,
        id = task_id,
        employee = request.user,
        status = Task.TaskStatusChoices.IN_PROGRESS
    )

    task.status = Task.TaskStatusChoices.REVIEW
    task.save()
    messages.success(request, "Task Status Has Been Changed To Review!")
    return redirect('home')
