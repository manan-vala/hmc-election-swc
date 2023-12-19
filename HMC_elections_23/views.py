
from .forms import FileUploadForm
import csv
from .models import Contestant, Position, Hostel, ReviewCategories, Vote, Setting, Stat
import pytz
from datetime import *
from dateutil import parser
from . import RSA
from HMC_elections.settings import MEDIA_ROOT, MEDIA_URL
from .models import Contestant, Setting
from pathlib import Path
from HMC_elections_23.models import Voter
from functools import wraps
import uuid
from django.shortcuts import render, redirect
from django.http import HttpResponse
import json
from .models import Voter, Hostel
import base64
import codecs
from .forms import FormWithCaptcha
from django.contrib.auth.decorators import login_required
from django.conf import settings as conf_settings
from slugify import slugify
reCaptchaKey = conf_settings.RECAPTCHA_PUBLIC_KEY


BLACKLIST = ["#N/A", "NA", ""]
#uploading voters for each hostel by reading csv 
def upload_voters(request):
    if not request.user.is_superuser:
        return HttpResponse(status=404)
    if request.method == 'POST':
        selected_hostel = request.POST.get('hostel', '')

        if (selected_hostel == ''):
            return redirect('upload_voters')
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Get the uploaded file
            uploaded_file = request.FILES['file']

            # Process the uploaded file
            reader = csv.reader(codecs.iterdecode(uploaded_file, 'utf-8'))

            # Name, Roll No, Email
            for row in reader:
                # Create a new Voter object for each row
                email = row[2]
                if email.strip() in BLACKLIST:
                    continue
                if ("@iitg.ac.in" not in email):
                    email += "@iitg.ac.in"
                try:
                    voter = Voter(name=row[0], email=email, roll_no=row[1], hostel=Hostel.objects.get(
                    name=selected_hostel), is_voted=False, department="x", degree="y")
                    voter.save()
                except Exception as e:
                    print(e)
                    print(row[0], email, row[1], selected_hostel)

    else:
        form = FileUploadForm()
    hostels = Hostel.objects.all()
    return render(request, 'upload_voters.html', {'form': form, 'hostels': hostels})


def upload_candidates(request):
    if not request.user.is_superuser:
        return HttpResponse(status=404)
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            reader = csv.reader(codecs.iterdecode(uploaded_file, 'utf-8'))
            for row in reader:
                name = row[0].strip()
                roll_no = row[1].strip()
                email = row[2].strip()
                position = row[3].strip()
                hostel = row[4].strip()
                agenda1 = row[5].strip()
                agenda2 = row[6].strip()
                agenda3 = row[7].strip()
                tagline = row[8].strip()
                # Convert username to email
                if "@iitg.ac.in" not in email:
                    email += "@iitg.ac.in"

                # Check if hostel exists
                try:
                    hostel = Hostel.objects.get(name=hostel)
                except Exception as e:
                    hostel = Hostel.objects.create(name=hostel, slug=slugify(hostel))

                # Check if position exists
                try:
                    position = Position.objects.get(name=position)
                except Exception as e:
                    return HttpResponse(f"{e} :: {position}")
                
                
                contestant = Contestant.objects.create(
                    name=name,
                    email=email,
                    post=position,
                    roll_no=roll_no,
                    hostel=hostel,
                    image=f"contestant_images/{roll_no}.png",
                    agenda_pdf=f"agendas/{roll_no}.pdf",
                    agenda1=agenda1,
                    agenda2=agenda2,
                    agenda3=agenda3,
                    tagline=tagline
                )
    else:
        form = FileUploadForm()
    return render(request, 'upload_candidates.html', {'form': form})

def index(request):
    hostels=Hostel.objects.all()
    if request.method == 'POST':
        selected_hostel = request.POST.get('hostel', '')
        if (selected_hostel == ''):
            return redirect('index')
        else:
            selected_hostel = Hostel.objects.get(name=selected_hostel)
            return redirect('homepage',selected_hostel.slug)
    return render(request, 'home.html', {'hostels': hostels})



def is_election_open(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        election_start_time = parser.parse(
            Setting.objects.get(key="election_start_time").value)
        election_end_time = parser.parse(
            Setting.objects.get(key="election_end_time").value)
        current_datetime = datetime.now(pytz.timezone('Asia/Calcutta'))
        # election_end_time = 2023-06-19 17:21:00 IST
        election_end_time = election_end_time.astimezone(
            current_datetime.tzinfo)
        election_start_time = election_start_time.astimezone(
            current_datetime.tzinfo)

        if current_datetime < election_start_time:
            return render(request, 'error.html', {'message': f'Elections have not started will start at {election_start_time}'})

        if current_datetime > election_end_time:
            return render(request, 'error.html', {'message': 'Elections have ended'})

        return function(request, *args, **kwargs)

    return wrap


def candidatesHomePage(request,hostel):
        contestants=[]
        try:
            hostel = Hostel.objects.get(slug=hostel)
        except:
            return HttpResponse(status=404)
        posts=Position.objects.all()
        for j in posts:
            post=Position.objects.get(name=j)
            contestants.append([post.short,post.name,Contestant.objects.filter(post=post,hostel=hostel).order_by('?')])
        
        return render(request,'homepage.html',{'hostel':hostel,'candidates':contestants,'posts':posts, 'media_root': MEDIA_ROOT, 'media_url': MEDIA_URL})


def login(request):
    return render(request, "login.html")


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
        if (Voter.objects.all().filter(email=email).exists()):
            try:
                voter = Voter.objects.get(email=email)
            except Exception as e:
                print(e)
                return render(request, 'error.html', {'message': 'You are not a recognized voter! Please login with your student id.'})
       
            if voter.is_voted:
                return render(request, 'error.html', {'message': 'You have already voted, hope we meet next year.'})
            else:
                return function(request, *args, **kwargs)
        else:
            message = "Sorry, we searched a lot! Couldn't find any matching entry with your name."
            return render(request, 'error.html', {'message': message})

    return wrap


def is_verified(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        captcha = request.session.get('human', False)
        image = request.session.get('image', False)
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
    request.session['ip'] = get_client_ip(request)
    uid = str(uuid.uuid1()).split('-')
    try:
        voter = Voter.objects.get(email=request.user.username)
        rollNumber = voter.roll_no
        dept = voter.department
    except:
        return redirect('verification')

    if request.method == 'POST':
        form = FormWithCaptcha(request.POST)
        if form.is_valid():
            request.session['human'] = True
            return redirect('vote')
        else:
            return redirect('verification')
    else:
        form = FormWithCaptcha()
        return render(request, 'verification.html', {'form': form, 'rollNumber': rollNumber, 'dept': dept, 'reCaptchaKey': reCaptchaKey, 'voter_id': uid[0].upper()})

# save user_image
@login_required
@is_valid
@is_election_open
def save_image(request):
    email = request.user.username
    voter = Voter.objects.get(email=email)
    image_name = str(voter.roll_no) + ".png"
    if request.method == 'POST':
        imagebase64 = request.POST['imagebase64data']
        try:
            with open(f'{Path(__file__).resolve().parent}/voter_images/{image_name}', 'wb') as f:
                f.write(base64.b64decode(imagebase64))
            voter.voter_image = image_name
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
                cont = Contestant.objects.get(
                    hostel=voter.hostel, post=selected, roll_no=choice)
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
                    lis.append({'position': position, 'candidate': 'NOTA'})
                else:
                    try:
                        cand = Contestant.objects.get(
                            hostel=voter.hostel, post=position, roll_no=voted_for)
                    except:
                        return redirect('vote')
                    lis.append({'position': position, 'candidate': cand})
            pos.append(lis)
        return render(request, 'review.html', {'categories': cats, 'candidates': pos, 'media_root': MEDIA_ROOT, 'media_url': MEDIA_URL})

    # Get all contestants
    contestantList = Contestant.objects.filter(
        hostel=voter.hostel, post=selected)
    data = {}
    for position in positions:
        voted_for = request.session.get(position.slug)
        if voted_for == 'NOTA':
            data[position.slug] = 'nota'
        elif voted_for == None:
            data[position.slug] = 'inactive'
        else:
            data[position.slug] = 'voted'

    return render(request, "vote.html", {'positions': positions, 'selected': selected.name, 'data': data, 'contestantList': contestantList, 'media_root': MEDIA_ROOT, 'media_url': MEDIA_URL})


def logout(request):
    logout(request)
    return render(request,"home.html")

def enterPrivKey(request):
    if not request.user.is_superuser:
        return HttpResponse(status=404)
        
    if  request.method=='POST':
        priv_key= request.POST['priv_key']
        votes=Vote.objects.all()
        Stat.objects.all().delete()
        for vote in votes:
            text=json.loads(RSA.decrypt(priv_key.encode(), vote.vote, password=None))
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
            ciphertext = RSA.encrypt(
                public_key, json.dumps(final_vote).encode())
            encrypted_vote = ciphertext
            print(voter.hostel)
            Vote.objects.create(vote=encrypted_vote, hostel=voter.hostel)
            voter.is_voted = True
            voter.save()
        return render(request, "thankyou.html")



def view_result(request):
    if not request.user.is_superuser:
        return HttpResponse(status=404)
    stats = Stat.objects.all()
    mapping = {}
    for stat in stats:
        key = (stat.position,stat.hostel)
        try:
            user=Contestant.objects.get(roll_no=stat.contestant)
        except Exception as e:
            user="NOTA"
        if key not in mapping.keys():
            mapping[key]={}
        
        if user not in mapping[key].keys():
            mapping[key][user] = 0
        
        mapping[key][user] += stat.no_of_vote
    
    return render(request, "result.html", {'data':mapping})