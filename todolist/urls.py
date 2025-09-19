from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('addTask/',views.addTask,name='addTask'),
    path('fetchTask/',views.fetchTask,name='fetchTask'),
    path('deleteTask/<int:pk>/',views.deleteTask,name='deleteTask'),
    path('edit/<int:pk>/',views.edit,name='edit'),
    path('editTask/<int:pk>/',views.editTask,name='editTask'),
    path('markComplete/<int:pk>/',views.markComplete,name='markComplete'),
    
]