from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def home(request):
    return render(request, 'app/index.html')
def addTask(request):
    if request.method=='POST':
        title=request.POST['task']
        newTask=Task.objects.create(title=title)
    return redirect("/fetchTask")
def fetchTask(request):
    tasks=Task.objects.all()
    return render(request,'app/index.html',{'tasks':tasks})
def deleteTask(request,pk):
    task=Task.objects.get(id=pk)
    task.delete()
    return redirect("/fetchTask")
def edit(request,pk):
    task=Task.objects.get(id=pk)
    return render(request,'app/edit.html',{'task':task})
def editTask(request,pk):
    task=Task.objects.get(id=pk)
    if request.method=="POST":
        title=request.POST['task']
        task.title=title
        task.save()
    return redirect("/fetchTask")
def markComplete(request,pk):
    task=Task.objects.get(id=pk)
    task.compeleted=True
    task.save()
    return redirect("/fetchTask")