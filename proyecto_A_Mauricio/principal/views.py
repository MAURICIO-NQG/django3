from django.http import HttpResponse
from django.shortcuts import render

def pruebas(request):
    return HttpResponse("Bienvenido a Django desde Unitecnar — Proyecto de Mauricio")

def template_view(request):
    return render(request, "index.html")
