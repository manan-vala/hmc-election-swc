from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload_voters',views.upload_voters,name="upload_voters"),
    path('upload_candidates',views.upload_candidates,name="upload_candidates"),
    path('home/<str:hostel>/',views.candidatesHomePage,name="homepage"),
    path('verification/', views.verification,name="verification"),
	path('save_image/', views.save_image,name="save_image"),
    path("login",views.login,name="login"),
    path("privatekey/",views.enterPrivKey,name="enterprivatekey"),
    path('vote/<str:post>',views.vote,name="named_vote"),
    path("vote",views.vote,name="vote"),
    path("vote_final", views.vote_final, name="vote_final"),
    path("view_result", views.view_result, name="view_result"),
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)