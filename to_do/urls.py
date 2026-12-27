from django.urls import path
from . import views

app_name = 'to_do'

urlpatterns = [

    path(
        '',
        views.task_list,
        name='list'
    ),

    path(
        'create/',
        views.create_task,
        name='create'
    ),

    path(
        'task/<int:task_id>/edit/',
        views.edit_task,
        name='edit'
    ),

    path(
        'task/<int:task_id>/toggle/',
        views.toggle_task_status,
        name='toggle_status'
    ),

    path(
        'task/<int:task_id>/delete/',
        views.delete_task,
        name='delete'
    ),

]