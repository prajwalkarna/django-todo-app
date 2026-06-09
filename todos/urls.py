from os import name

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("complete/<int:todo_id>/", views.complete_todo, name="complete_todo"),
    path("delete/<int:todo_id>/", views.delete_todo, name="delete_todo"),
]
