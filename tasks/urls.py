from django.urls import path
from .views import (
    home,
    mark_task_to_in_progress,
    mark_task_to_in_review
)

urlpatterns = [
    path('', home, name='home'),
    path('mark/progress/<int:task_id>/', mark_task_to_in_progress, name="mark_progress"),
    path('mark/review/<int:task_id>/', mark_task_to_in_review, name="mark_review"),
]