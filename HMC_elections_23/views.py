import datetime
from functools import wraps
from django.shortcuts import render,redirect
from django.http import HttpResponse
from HMC_elections_23.models import Voter
from django.contrib.auth.decorators import login_required
import uuid


from .models import Contestant

def index(request):
    return HttpResponse("Welcome to gymkhana election")

def login(request):
    return render(request,"index.html")

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def is_valid(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        # q=datetime(2023,5,1,19,30,0,0)
        # if q<datetime.now():
        #     return render(request,'error.html',{'message': 'Voting Time is over.See you next year'})
        username = request.user.username
        try:
            rollNumber = int(request.user.last_name) #this contains the roll_number coming from the request
        except:
            rollNumber = 1
            return render(request,'error.html',{'message': 'You are not a recognized voter! Please login with your student id.'})
        keys_bool = request.session.get('ready',True)
        # keys_bool = True
        if (Voter.objects.all().filter(username=username).exists() or Voter.objects.all().filter(rollNumber=int(rollNumber)).exists()) and keys_bool:
            try:
                voter = Voter.objects.get(username=username)
            except:
                voter = Voter.objects.get(rollNumber=rollNumber)
                voter.username = username
                voter.save()
            if voter.final_submit:
                return render(request,'error.html',{'message':'You Have already voted, hope we meet next year.'})
            else:
                return function(request, *args, **kwargs)  
        else:
            if not keys_bool:
                message = 'You are a bit early. Kindly volunteer in setting up the polling booth.'
            else:
                message = "Sorry, we searched a lot! Couldn't find any matching entry with your name."
            return render(request,'error.html',{'message': message})

    return wrap

@is_valid
@login_required
def verification(request):
    request.session['ip'] = get_client_ip(request)
    y = "student at"
    uid = str(uuid.uuid1()).split('-')
    #return HttpResponse(request.user.last_name)
    try:
        voter = Voter.objects.get(username = request.user.username)
        rollNumber = voter.rollNumber
        dept = dept.rollNumber
        year = 21-int(str(voter.rollNumber)[:2])
        if year == 1:
            y = "1st Year"
        elif year == 2:
            y= "2nd year"
        elif year == 3:
            y="3rd year"
        elif year == 4:
            y="4th year"
    except:
        return HttpResponse("Not found")  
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
