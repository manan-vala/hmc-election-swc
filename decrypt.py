from HMC_elections_23.models import *
import pytz
from datetime import *
from dateutil import parser
from pathlib import Path
from functools import wraps
from django.shortcuts import render, redirect
from django.http import HttpResponse
import json
from django.contrib.auth.decorators import login_required
from django.conf import settings as conf_settings
import os
import json
from HMC_elections_23 import RSA

with open('key.txt') as f:
    priv_key=f.read()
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
    print("decrypted")

print("done")