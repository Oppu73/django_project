from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("buses/", views.bus_list, name="bus_list"),
    path("buses/add/", views.add_bus, name="add_bus"),
    path("buses/<int:pk>/edit/", views.edit_bus, name="edit_bus"),
    path("buses/<int:pk>/delete/", views.delete_bus, name="delete_bus"),
]
