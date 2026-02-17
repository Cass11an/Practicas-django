from django.http import HttpResponse
from .models import Task
from django.shortcuts import render, redirect


def home(request):
    return HttpResponse('<h1>Hola! Estamos respondiendo desde Django</h1>')

def Tasklist(request):
    allTask = Task.objects.all()
    context = {
        'tasks': allTask,
        'pageTitle': 'Lista de todas las tareas'
    }
    
    return render(request, 'tasks/task_list.html', context)

def create_task(request):
    if request.method == 'POST':
        #obtener los datos del formulario
        title = request.POST.get('title')
        description = request.POST.get('description')

        #crea la tarea en la base de datos
        Task.objects.create(title=title, description=description)

        return redirect('task-list')
    
    else:
        return render(request, 'tasks/create_task.html')
