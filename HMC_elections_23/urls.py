from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload',views.upload_file_voter,name="upload"),
    path('home/<str:hostel>/',views.candidatesHomePage,name="homepage"),
    path('verification/', views.verification,name="verification"),
	path('save_image/', views.save_image,name="save_image"),
    path("login",views.login,name="login"),
    path('vote/<str:post>',views.vote,name="named_vote"),
    path("vote",views.vote,name="vote"),
    path("error",views.error,name="error"),
    path("thanku",views.thanku,name="thanku"),
    path("vote_final", views.vote_final, name="vote_final")
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)