from django.contrib import admin
from .models import Contestant,Voter,Vote,Setting,Stat,Hostel,Position, ReviewCategories
admin.site.register(Vote)
admin.site.register(Setting)
admin.site.register(Stat)
admin.site.register(Hostel)
admin.site.register(Position)

@admin.register(Contestant)
class ContestantCategoriesAdmin(admin.ModelAdmin):
    search_fields=['email']

@admin.register(Voter)
class VotersCategoriesAdmin(admin.ModelAdmin):
   search_fields=['email']
   readonly_fields = ('is_voted',)


@admin.register(ReviewCategories)
class ReviewCategoriesAdmin(admin.ModelAdmin):
    filter_horizontal = ('positions',)
