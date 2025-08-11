from django.shortcuts import render, redirect
from django.views import View
from task_module.forms import TaskModelForm
from task_module.models import Task


# Create your views here.

class EditTaskView(View):
    def get(self, request, pk):
        task = Task.objects.get(pk=pk, user=request.user)
        task_form = TaskModelForm(instance=task)
        context = {
            'task_form': task_form,
            'task': task
        }
        return render(request, 'task_module/edit-task.html', context)

    def post(self, request, pk):
        task = Task.objects.get(pk=pk, user=request.user)
        task_form = TaskModelForm(request.POST, instance=task)
        if task_form.is_valid():
            task_form.save()
            return redirect('list_task')
        context = {
            'task_form': task_form,
            'task': task
        }
        return render(request, 'task_module/edit-task.html', context)


class ListTaskView(View):
    def get(self, request):
        tasks = Task.objects.filter(user=request.user)
        context = {
            'tasks': tasks
        }
        return render(request, 'task_module/list-task.html', context)

    def post(self, request):
        tasks = Task.objects.filter(user=request.user)
        context = {
            "tasks": tasks
        }
        return render(request, 'task_module/list-task.html', context)


class AddTaskView(View):
    def get(self, request):
        task_form = TaskModelForm()
        context = {
            'task_form': task_form
        }
        return render(request, 'task_module/add-task.html', context)

    def post(self, request):
        task_form = TaskModelForm(request.POST)
        if task_form.is_valid():
            task = task_form.save(commit=False)
            task.user = request.user
            task.save()
            redirect('show_home')
        context = {
            "task_form": task_form
        }
        return render(request, 'task_module/add-task.html', context)
