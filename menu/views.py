from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def index(request):
    return render(request, 'menu/index.html')

def desayunos(request):
    return render(request, 'menu/desayuno.html')

def almuerzos(request):
    return render(request, 'menu/almuerzo.html')

def cenas(request):
    return render(request, 'menu/cena.html')