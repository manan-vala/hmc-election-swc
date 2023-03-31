from django.shortcuts import render, redirect
from django.http import HttpResponse
import json
from .models import Voter
import base64
from .forms import FormWithCaptcha
from django.contrib.auth.decorators import login_required
from django.conf import settings as conf_settings
reCaptchaKey=conf_settings.RECAPTCHA_PUBLIC_KEY
# from voter.views import is_valid
import uuid



def index(request):
    return HttpResponse("Welcome to gymkhana election")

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

# verification
# @login_required
def verification(request):
    # request.session['ip']=get_client_ip(request)
    y = "student at"
    
        
    
    voter = 'siddhant'
    rollNumber = 210107081
    dept = 'CL'
    
 
    if  request.method=='POST':
       
        
            
        form = FormWithCaptcha(request.POST)
        # voter.hostel = request.POST.get('hostel_data','0')
        # voter.save()
        #print(voter.get_hostel_display())
        if form.is_valid():
            #print('u are not a robot')
            request.session['human']= True
            return redirect('Vote')
        else:
            return redirect('captcha')
    else:
       form = FormWithCaptcha()
       print(reCaptchaKey)
       return render(request, 'verification.html', {'form': form,'rollNumber':rollNumber,'dept':dept,'year':y,'hostel':HOSTELS,'reCaptchaKey':reCaptchaKey})