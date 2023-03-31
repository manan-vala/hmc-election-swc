from django.shortcuts import render
from django.http import HttpResponse
from .models import Contestant

def index(request):
    return HttpResponse("Welcome to gymkhana election")

def login(request):
    return render(request,"index.html")

def temp(request):
    return HttpResponse("you are at correct page")

def vote(request):
    positions = [{
        'GS': 'GeneralSecretary',
        'Mess': 'MessConvener',
        'Tech':'TechnicalSecretary',
        'Cult':'CulturalSecretary',
        'Welfy':'WelfareSecretary',
        'Sports':'SportsSecretary',
        'MaintSecy':'MaintenanceSecretary',
        'LitSecy':'LibrarySecretary',
    }]
    return render(request,"vote.html",{'positions': positions})

def error(request):
    return render(request,"error.html",{'message': 'Voting Time is over.See you next year'})

def thanku(request):
   
    return render(request,"thankyou.html")