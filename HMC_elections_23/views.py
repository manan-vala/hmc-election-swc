from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return HttpResponse("Welcome to gymkhana election")

def login(request):
    return render(request,"index.html")

def temp(request):
    return HttpResponse("you are at correct page")