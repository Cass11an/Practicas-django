from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.Tasklist, name='task-list'),
    path('about/', views.create_task, name='create_task'),
]