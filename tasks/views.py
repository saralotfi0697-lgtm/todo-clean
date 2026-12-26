from django.shortcuts import render , redirect , get_object_or_404
from .models import Task
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
@login_required
def home(request):
    if request.method=='POST':
        title=request.POST.get('title')
        description=request.POST.get('description')
        is_done=request.POST.get('is_done')=='True'
        title=title.strip()
        if title!="":
            Task.objects.create(title=title , description=description , is_done=is_done , user=request.user)
        else:
            messages.error(request , 'عنوان نباید خالی باشه!')
        return redirect('home')

    
    tasks=Task.objects.filter(user=request.user)
    q=request.GET.get('q')
    if q:
        tasks=tasks.filter(title__icontains=q)
    return render(request,'tasks/home.html', {'tasks':tasks , 'count':len(tasks)})
@login_required
def delete_task(request,task_id):
    if request.method=='POST':
        task=get_object_or_404(Task,id=task_id,user=request.user)
        task.delete()
    return redirect('home')
@login_required
def edit_task(request,task_id):
    task=get_object_or_404(Task,id=task_id,user=request.user)
    if request.method=='POST':
        title=request.POST.get('title')
        description=request.POST.get('description')
        is_done=request.POST.get('is_done')=='True'
        task.is_done=is_done
        task.description=description
        title=title.strip()
        if title!="":
            task.title=title
            task.save()
            return redirect('home')
        else:
            task.save()
            messages.error(request,'عنوان نباید خالی باشه!')
            return redirect('edit_task',task_id=task.id)
    return render(request,'tasks/edit.html',{'task':task})
def signup(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=UserCreationForm()
    return render(request,'registration/signup.html',{'form':form})
    
         
# Create your views here.

