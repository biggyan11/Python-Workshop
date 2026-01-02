from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_movie, name="list_movie"),
    path("create/", views.create_movie, name="create_movie"),
    path("update/<int:pk>/", views.update_movie, name="update_movie"),
    path("delete/<int:pk>/", views.delete_movie, name="delete_movie"),
]

