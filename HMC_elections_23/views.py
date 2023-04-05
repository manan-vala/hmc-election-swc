from django.shortcuts import render, redirect
from django.http import HttpResponse
import json
from .models import Contestant, Position,Hostel, ReviewCategories, Vote, Setting, Stat
import base64
from .forms import FormWithCaptcha,EnterPrivateKey
from django.contrib.auth.decorators import login_required
from django.conf import settings as conf_settings
reCaptchaKey=conf_settings.RECAPTCHA_PUBLIC_KEY
import uuid
import datetime
from functools import wraps
from HMC_elections_23.models import Voter
from pathlib import Path
from . import RSA
from HMC_elections.settings import MEDIA_ROOT, MEDIA_URL
from dateutil import parser
from datetime import *
import pytz



hostels= [
        'BRAHMAPUTRA',
        'DHANSIRI',
        'DIBANG',
        'DIHING',
        'DISANG',
        'KAMENG',
        'KAPILI',
        'LOHIT',
        'MANAS',
        'MARRIED SCHOLARS HOSTEL',
        'SIANG',
        'SUBHANSIRI',
        'UMIAM',
        'BARAK',
]
def index(request):
    hostels=Hostel.objects.all()
    if request.method == 'POST':
        selected_hostel = request.POST.get('hostel', '') 
        hostel=Hostel.objects.get(name=selected_hostel)
        slug=hostel.slug
        print(slug)
        if (selected_hostel == ''):
            return redirect('index')
        else:
            return redirect('/home/'+slug)
    return render(request,'home.html',{'hostels':hostels})


def is_election_open(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        election_start_time = parser.parse(Setting.objects.get(key="election_start_time").value)
        election_end_time = parser.parse(Setting.objects.get(key="election_end_time").value)
        current_datetime =  datetime.now(pytz.timezone('Asia/Calcutta'))
        # election_end_time = 2023-06-19 17:21:00 IST
        election_end_time = election_end_time.astimezone(current_datetime.tzinfo)
        election_start_time = election_start_time.astimezone(current_datetime.tzinfo)

        if current_datetime < election_start_time :
            return render(request,'error.html',{'message': f'Elections have not started will start at {election_start_time}'})
        

        if current_datetime > election_end_time :
            return render(request,'error.html',{'message': 'Elections have ended'})

        return function(request, *args, **kwargs)  

    return wrap


def candidatesHomePage(request,hostel):
        hostel=hostel.capitalize()
        contestants=[]
        Hostels = Hostel.objects.get(name=hostel)
        posts=Position.objects.all()
        for j in posts:
            post=Position.objects.get(name=j)
            contestants.append([post.short,post.name,Contestant.objects.filter(post=post,hostel=Hostels).order_by('?')])
        
        return render(request,'homepage.html',{'hostel':Hostels,'candidates':contestants,'posts':posts})
        
         

def login(request):
    return render(request,"login.html")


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
@is_election_open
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

# save user_image
@login_required
@is_valid
@is_election_open   
def save_image(request):
    email = request.user.username
    voter = Voter.objects.get(email = email)
    image_name = str(voter.roll_no) + ".png"
    if request.method == 'POST':
        imagebase64= request.POST['imagebase64data']
        try:
            with open(f'{Path(__file__).resolve().parent}/voter_images/{image_name}','wb') as f:
                f.write(base64.b64decode(imagebase64))
            voter.voter_image=image_name
            voter.save()
            print("hello")
            request.session['image'] = True
        except Exception as e:
            print(e)
            return HttpResponse('something went wrong')
        return redirect('verification')
    else:
        return redirect('verification')

@login_required
@is_verified
@is_valid
@is_election_open
def vote(request, post="default"):
    # Get voter
    try:
        voter = Voter.objects.get(email=request.user.username)
    except:
        voter = Voter.objects.get(roll_no=request.user.last_name)

    positions = Position.objects.all()

    # Get selected post
    selected = positions[0]
    for position in positions:
        if position.slug == post:
            selected = position
    
    if request.method == "POST":
        try:
            choice = request.POST['choice']
        except:
            return redirect('vote')
        if choice == selected.name:
            request.session[selected.slug] = "NOTA"
        else:
            try:
                cont = Contestant.objects.get(hostel=voter.hostel, post=selected, roll_no=choice)
            except Exception as e:
                print(e)
                print(f"1 {voter.hostel}{selected}{choice}")
                return redirect('vote')
            request.session[selected.slug] = cont.roll_no

        for position in positions:
            if not request.session.get(position.slug):   
                return redirect('named_vote', position.slug)
        categories = ReviewCategories.objects.all()
        cats = []
        pos = []
        for category in categories:
            cats.append(category)
            lis = []
            for position in category.positions.all():
                voted_for = request.session.get(position.slug)
                if voted_for == 'NOTA':
                    lis.append({'position':position, 'candidate':'NOTA'})
                else:
                    try:
                        cand = Contestant.objects.get(hostel=voter.hostel, post=position, roll_no=voted_for)
                    except Exception as e:
                        print(e)
                        print(f"2 {voter.hostel}{position}{voted_for}")
                        return redirect('vote')
                    lis.append({'position':position, 'candidate':cand})
            pos.append(lis)
        return render(request,'review.html',{'categories':cats, 'candidates':pos, 'media_root': MEDIA_ROOT, 'media_url': MEDIA_URL,
         'post':post})

    # Get all contestants
    contestantList = Contestant.objects.filter(hostel=voter.hostel, post=selected)
    data = {}
    for position in positions:
        voted_for = request.session.get(position.slug)
        if voted_for == 'NOTA':
            data[position.slug] = 'nota'
        elif voted_for == None:
            data[position.slug] = 'inactive'
        else:
            data[position.slug] = 'voted'

    return render(request,"vote.html",{'positions': positions,'selected':selected.name, 'data':data, 'contestantList':contestantList,'media_root': MEDIA_ROOT, 'media_url': MEDIA_URL})

def logout(request):

    logout(request)

    return render(request,"home.html")

def enterPrivKey(request):
    if  request.method=='POST':
        priv_key= request.POST['priv_key']
        key=priv_key
        votes=Vote.objects.all()
        Stat.objects.all().delete()
        for vote in votes:
            text=json.loads(RSA.decrypt(key.encode(), vote.vote, password=None))
            for key,value in text.items():
                try:
                    contestant=Stat.objects.get(contestant=value, hostel=vote.hostel, position=Position.objects.get(slug=key))
                except:
                    contestant=Stat.objects.create(contestant=value,no_of_vote=0,hostel=vote.hostel,position=Position.objects.get(slug=key))
                contestant.no_of_vote+=1
                contestant.save()
        return redirect('enterprivatekey')
    else:
       return render(request, 'enterkey.html')


@login_required
@is_verified
@is_valid
@is_election_open
def vote_final(request):
    if request.method == "POST":
        # Get voter
        try:
            voter = Voter.objects.get(email=request.user.username)
        except:
            voter = Voter.objects.get(roll_no=request.user.last_name)
        try:
            choice = request.POST['choice']
        except:
            return redirect('vote')
        if choice == "done":
            # Check All Voted
            positions = Position.objects.all()
            final_vote = {}
            for position in positions:
                if not request.session.get(position.slug):
                    return redirect('vote')
                final_vote[position.slug] = request.session.get(position.slug)
            public_key = Setting.objects.get(key="public_key").value.encode()
            ciphertext = RSA.encrypt(public_key, json.dumps(final_vote).encode())
            encrypted_vote = ciphertext
            print(voter.hostel)
            Vote.objects.create(vote=encrypted_vote, hostel=voter.hostel)
            voter.is_voted = True
            voter.save()
        return render(request, "thankyou.html")