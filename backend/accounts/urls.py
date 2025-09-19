from django.urls import path
from . import views
urlpatterns = [
    path('me/', views.me),
    path('magic/send/', views.send_magic_link),
    path('magic/<str:token>/', views.magic_login),
]
