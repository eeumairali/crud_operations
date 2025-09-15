from django.urls import path
from .views import index, create_task, update_task, delete_task

urlpatterns = [
    path('main/', index, name='index'),
    path('create/', create_task, name='create_task'),
    path('update/<int:task_id>/', update_task, name='update_task'),
    path('delete/<int:task_id>/', delete_task, name='delete_task'),
]

# we will search website.com/todo_app/main to see this page