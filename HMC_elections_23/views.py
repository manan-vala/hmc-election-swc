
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
    return render(request,"index.html")


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

HOSTELS = (
        ('0','HOSTEL NOT ALLOTED'),
        ('1','BRAHMAPUTRA'),
        ('2','DHANSIRI'),
        ('3','DIBANG'),
        ('4','DIHING'),
        ('5','DISANG'),
        ('6','KAMENG'),
        ('7','KAPILI'),
        ('8','LOHIT'),
        ('9','MANAS'),
        ('10','MARRIED SCHOLARS HOSTEL'),
        ('11','SIANG'),
        ('12','SUBHANSIRI'),
        ('13','UMIAM'),
        ('14','BARAK'),
)

def vote(request):
    return HttpResponse('your captcha worked!! And you have been identified as a human')

def saveImage(request):
    return HttpResponse("hello")
def geo(request):
    return HttpResponse('geo')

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



# verification
@login_required
# @is_valid
def verification(request):
    request.session['ip']=get_client_ip(request)
    y = "student at"
    uid = str(uuid.uuid1()).split('-')
        
    voter='siddhant'
    rollNumber=210107081
    dept="CL"
    # try:
    #         voter = Voter.objects.get(username = request.user.username)
    #         rollNumber = voter.rollNumber
    #         dept = voter.dept
               
    # except:
    #     return redirect('captcha')
    
 
    if  request.method=='POST':
       
        
            
        form = FormWithCaptcha(request.POST)
        # voter.hostel = request.POST.get('hostel_data','0')
        # voter.save()
        #print(voter.get_hostel_display())
        if form.is_valid():
            #print('u are not a robot')
            request.session['human']= True
            return redirect('vote')
        else:
            return redirect('captcha')
    else:
       form = FormWithCaptcha()
 
       return render(request, 'verification.html', {'form': form,'rollNumber':rollNumber,'dept':dept,'year':y,'hostel':HOSTELS,'reCaptchaKey':reCaptchaKey,'voter_id':uid[0].upper()})



 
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

