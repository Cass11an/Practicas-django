from django.http import HttpResponse
from .models import Task
from django.shortcuts import render, redirect
from rest_framework import viewsets, generics
from .serializers import TaskSerializer, UserSerializer
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny, IsAuthenticated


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

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    ##que va a hacer esto? va a crear un endpoint. genera el crud para este modelo.
    permission_classes = [IsAuthenticated] 


class RegisterViewSet(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny] 
    serializer_class = UserSerializer