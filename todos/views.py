# from django.http import HttpResponse //1
from django.shortcuts import get_object_or_404, redirect, render

from .models import Todo


def home(request):

    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Todo.objects.create(title=title)
        return redirect("home")

    todos = Todo.objects.all()
    context = {
        "todos": todos,
    }
    # return HttpResponse("Hello! My Todo App is working!") //1
    return render(request, "todos/home.html", context)


def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.completed = True
    todo.save()
    return redirect("home")


def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.delete()
    return redirect("home")
