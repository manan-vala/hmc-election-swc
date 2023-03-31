from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('verification/', views.verification,name="captcha"),
	path('geo/', views.geo,name="geo"),
	path('image/', views.saveImage,name="image"),
    path('vote/',views.vote,name='Vote')
]