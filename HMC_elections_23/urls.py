from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('verification/', views.verification,name="verification"),
	path('save_image/', views.saveImage,name="save_image"),
    path("login",views.login,name="login"),
    path("accounts/profile",views.temp,name="temp"),
    path("vote",views.vote,name="vote"),
    path("error",views.error,name="error"),
    path("thanku",views.thanku,name="thanku")

]