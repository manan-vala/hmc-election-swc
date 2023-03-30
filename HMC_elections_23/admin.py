from django.contrib import admin
from .models import Contestant,Voter,Vote,Setting,Stat

admin.site.register(Voter)
admin.site.register(Contestant)
admin.site.register(Vote)
admin.site.register(Setting)
admin.site.register(Stat)
# Register your models here.
