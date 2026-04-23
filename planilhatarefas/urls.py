from django.urls import path, include
from . import views

urlpatterns = [
    path('tarefas/', views.planilhatarefas, name='planilhatarefas'),
    path('sapplanilha/', views.recarregar_projetos, name='recarregar_projetos'),
]
