from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Task
from .forms import TaskForm


def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, 'وظیفه با موفقیت ثبت شد.')
            return redirect('to_do:list')

    else:
        form = TaskForm()

    return render(request, 'to_do/create_task.html', {
        'form': form,
    })


def task_list(request):
    tasks = Task.objects.all().order_by('id')

    return render(request, 'to_do/task_list.html', {
        'tasks': tasks,
    })


def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()

            messages.success(request, 'وظیفه با موفقیت ویرایش شد.')
            return redirect('to_do:list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'to_do/edit_task.html', {
        'form': form,
        'task': task,
    })


@require_POST
def toggle_task_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if task.status == 'pending':
        task.status = 'completed'
        task.completed_at = timezone.now()
    else:
        task.status = 'pending'
        task.completed_at = None

    task.save(update_fields=['status', 'completed_at'])

    return redirect('to_do:list')


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    task.delete()

    messages.success(request, 'وظیفه با موفقیت حذف شد.')
    return redirect('to_do:list')
