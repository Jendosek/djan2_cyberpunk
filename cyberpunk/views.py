from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def gallery(request):
    return render(request, 'gallery.html')

def world(request):
    return render(request, 'world.html')

def characters(request):
    return render(request, 'characters.html')
