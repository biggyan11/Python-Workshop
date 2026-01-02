from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Movies


def list_movie(request):
    movies = Movies.objects.all()
    return render(request, "home/index.html", {"movies": movies})


def create_movie(request):
    if request.method == "POST":
        name = request.POST.get("name")
        Movies.objects.create(name=name)
        return redirect("list_movie")
    return render(request, "home/create.html")


def update_movie(request, pk):
    movie = get_object_or_404(Movies, pk=pk)
    if request.method == "POST":
        movie.name = request.POST.get("name")
        movie.save()
        return redirect("list_movie")
    return render(request, "home/update.html", {"movie": movie})


def delete_movie(request, pk):
    movie = get_object_or_404(Movies, pk=pk)
    if request.method == "POST":
        movie.delete()
        return redirect("list_movie")
    return render(request, "home/delete.html", {"movie": movie})


def about_view(request):
    return HttpResponse("<h1>About Us</h1>")