from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import game_list,game_detail
urlpatterns = [
    path('', game_list, name='game_list'),
    path('game/<slug:slug>/', game_detail, name='game_detail'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)