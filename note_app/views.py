from django.shortcuts import render,redirect
from .models import Note
from django.contrib import messages
def index(request):
    notes = Note.objects.all()
    if request.method =='POST':
        item = request.POST['task']
        task_create =Note.objects.create(task=item)
        task_create.save()
        messages.success(request,'Task Added Successfully')
        return redirect('index')
    return render (request, "index.html",{'notes':notes})


def delete_task(request ,id):
    task = Note.objects.get(id=id)
    task.delete()
    messages.success(request,'Task Deleted Successfully')
    return redirect('index')

def edit_task(request ,id):
    note =Note.objects.get(id =id)
    if request.method =='POST':
        note.task = request.POST['task']
        note.save()
        messages.success(request,'Task Edited Successfully')
        return redirect('index')
    return render(request, 'edit.html' , {'note' : note})
    