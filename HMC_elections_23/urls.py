from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views
from .models import Position
position= Position.objects.all()
slug=position[0].slug
# slug = "default-slug"  

urlpatterns = [
    path('', views.index, name='index'),
    path('upload_voters',views.upload_voters,name="upload_voters"),
    path('upload_candidates',views.upload_candidates,name="upload_candidates"),  
    path("login",views.login,name="login"),
    path("vote/"+slug,views.vote,name="vote"),
    path('vote/<str:post>',views.vote,name="named_vote"),
    path("vote_final", views.vote_final, name="vote_final"),
    path("view_result", views.view_result, name="view_result"),
    path("privatekey/",views.enterPrivKey,name="enterprivatekey"),
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
