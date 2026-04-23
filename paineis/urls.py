from django.urls import path, include
from . import views

urlpatterns = [
    path('painel', views.painel, name='painel'),
]
