from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import Task
from .forms import TaskForm

# Create your views here.


def index(request):
    return HttpResponse("Hello, world. You're at the todoapp index.")


def todoapp(request):
    tasks = Task.objects.all().order_by('-created_at')
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todoapp')
    else:
        form = TaskForm()
    return render(request, 'index.html', {'form': form, 'tasks': tasks})



def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('todoapp')  # Change 'home' to your task list view name

def toggle_task_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_done = not task.is_done
    task.save()
    return redirect('todoapp')


def aboutapp(request):
    return render(request, 'about.html')