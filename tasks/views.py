from django.shortcuts import render , redirect , get_object_or_404
from .models import Task
from django.contrib import messages
def home(request):
    if request.method=='POST':
        title=request.POST.get('title')
        description=request.POST.get('description')
        is_done=request.POST.get('is_done')=='True'
        title=title.strip()
        if title!="":
            Task.objects.create(title=title , description=description , is_done=is_done)
        else:
            messages.error(request , 'عنوان نباید خالی باشه!')
        return redirect('home')

    
    tasks=Task.objects.all()
    q=request.GET.get('q')
    if q:
        tasks=tasks.filter(title__icontains=q)
    return render(request,'tasks/home.html', {'tasks':tasks , 'count':len(tasks)})
def delete_task(request,task_id):
    if request.method=='POST':
        task=get_object_or_404(Task,id=task_id)
        task.delete()
    return redirect('home')
def edit_task(request,task_id):
    task=get_object_or_404(Task,id=task_id)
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
# Create your views here.


