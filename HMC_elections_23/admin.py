from django.contrib import admin
from .models import Contestant,Voter,Vote,Setting,Stat,Agenda,Hostel,Position, ReviewCategories

admin.site.register(Voter)
# admin.site.register(Contestant)
admin.site.register(Vote)
admin.site.register(Setting)
admin.site.register(Stat)
admin.site.register(Agenda)
admin.site.register(Hostel)
admin.site.register(Position)

@admin.register(Contestant)
class ContestantAdmin(admin.ModelAdmin):
    filter_horizontal = ('agendas',)


@admin.register(ReviewCategories)
class ReviewCategoriesAdmin(admin.ModelAdmin):
    filter_horizontal = ('positions',)