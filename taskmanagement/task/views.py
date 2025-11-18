from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def home(request):
    a=taskmodel.objects.all()
    return render(request,'home.html',{'k':a})
def add_task(request):
    if request.method=='POST':
        a=request.POST['title']
        b=request.POST['desc']
        c=request.POST['deadline']
        taskmodel.objects.create(name=a,desc=b,deadline=c)
        return redirect('home')
    return render(request,'add.html')
def update(request,id):
    a=taskmodel.objects.get(id=id)
    if request.method=='POST':
        a.name=request.POST['title']
        a.desc=request.POST['desc']
        a.deadline=request.POST['deadline']
        a.save()
        return redirect('home')
    return render(request,'update.html',{'d':a})

def delete(request,id):
    a=taskmodel.objects.get(id=id)
    b=Historytaskmodel.objects.create(name=a.name,desc=a.desc,deadline=a.deadline)
    b.save()
    a.delete()
    return redirect('home')
def history_read(request):
    a=Historytaskmodel.objects.all()
    return render(request,'history.html',{'k':a})
def restore(request,id):
    a=Historytaskmodel.objects.get(id=id)
    b=taskmodel.objects.create(name=a.name,desc=a.desc,deadline=a.deadline)
    b.save()
    a.delete()
    return redirect('home')
def history_delete(request,id):
    Historytaskmodel.objects.get(id=id).delete()
    return redirect('history')

def restore_all(request):
    a=Historytaskmodel.objects.all()
    for i in a:
        b=taskmodel.objects.create(name=i.name,desc=i.desc,deadline=i.deadline)
        b.save()
    a.delete()
    return redirect('history')
def delete_all(request):
     Historytaskmodel.objects.all().delete()
     return redirect('history')


