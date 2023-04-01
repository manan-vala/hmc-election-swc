from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('verification/', views.verification,name="verification"),
	path('geo/', views.geo,name="geo"),
	path('image/', views.saveImage,name="image"),
    path("login",views.login,name="login"),
    path("accounts/profile",views.temp,name="temp"),
    path("vote/",views.vote,name="vote"),
    path("error",views.error,name="error"),
    path("thanku",views.thanku,name="thanku")

]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)