from django.shortcuts import render, redirect
from django.http import HttpResponse
import json
from .models import Voter
import base64
from .forms import FormWithCaptcha
from django.contrib.auth.decorators import login_required
from django.conf import settings as conf_settings
reCaptchaKey=conf_settings.RECAPTCHA_PUBLIC_KEY
import uuid
import datetime
from functools import wraps
from HMC_elections_23.models import Voter
from .models import Contestant


def index(request):
    return HttpResponse("Welcome to gymkhana election")


def login(request):
    return render(request,"login.html")


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def saveImage(request):
    return HttpResponse("hello")

def is_valid(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        email = request.user.username
        try:
            rollNumber = int(request.user.last_name) #this contains the roll_number coming from the request
        except Exception as e:
            rollNumber = 1
            return render(request,'error.html',{'message': 'You are not a recognized voter! Please login with your student id.'})
        if (Voter.objects.all().filter(email=email).exists() or Voter.objects.all().filter(roll_no=rollNumber).exists()):
            try:
                voter = Voter.objects.get(email=email)
            except:
                voter = Voter.objects.get(roll_no=rollNumber)
                voter.email = email
                voter.save()
            if voter.is_voted:
                return render(request,'error.html',{'message':'You have already voted, hope we meet next year.'})
            else:
                return function(request, *args, **kwargs)  
        else:
            message = "Sorry, we searched a lot! Couldn't find any matching entry with your name."
            return render(request,'error.html',{'message': message})

    return wrap

def is_verified(function):
  @wraps(function)
  def wrap(request, *args, **kwargs):
    captcha = request.session.get('human',False)
    image = request.session.get('image',False)
    b = captcha and image
    if not b:
        return redirect('verification')
    else:
        return function(request, *args, **kwargs)    
  return wrap

# verification
@login_required
@is_valid
def verification(request):
    request.session['ip']=get_client_ip(request)
    uid = str(uuid.uuid1()).split('-')
    try:
        voter = Voter.objects.get(email = request.user.username)
        rollNumber = voter.roll_no
        dept = voter.department 
    except:
        return redirect('verification') 
 
    if  request.method=='POST':
        form = FormWithCaptcha(request.POST)
        if form.is_valid():
            request.session['human']= True
            return redirect('vote')
        else:
            return redirect('verification')
    else:
       form = FormWithCaptcha()
       return render(request, 'verification.html', {'form': form,'rollNumber':rollNumber,'dept':dept,'reCaptchaKey':reCaptchaKey,'voter_id':uid[0].upper()})

@login_required
@is_verified
@is_valid
def vote(request, post_got="default"):
    voter = Voter.objects.get(email = request.user.username)
    voter.hostel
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

