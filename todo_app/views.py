from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from .models import Task


def index(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', {"name": "UMAIR", "tasks": tasks})

# Create Task
def create_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
            return redirect('index')
    return render(request, 'create_task.html')

# Update Task
def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        completed = request.POST.get('completed') == 'on'
        task.title = title
        task.completed = completed
        task.save()
        return redirect('index')
    return render(request, 'update_task.html', {'task': task})

# Delete Task
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('index')
    return render(request, 'delete_task.html', {'task': task})