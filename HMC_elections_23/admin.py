from django.contrib import admin
from .models import Contestant,Voter,Vote,Setting,Stat,Agenda

admin.site.register(Voter)
admin.site.register(Contestant)
admin.site.register(Vote)
admin.site.register(Setting)
admin.site.register(Stat)
admin.site.register(Agenda)
# Register your models here.
