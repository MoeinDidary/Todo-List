from django.urls import path
from . import views

urlpatterns = [
    path('add-task', views.AddTaskView.as_view(), name='add_task'),
    path('list-task', views.ListTaskView.as_view(), name='list_task'),

    path('edit-task/<int:pk>/', views.EditTaskView.as_view(), name='edit_task'),
]
