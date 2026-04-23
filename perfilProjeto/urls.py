from django.urls import path, include
from . import views

urlpatterns = [
    path('projeto/<int:id>/', views.projeto_detalhe, name='projeto_detalhe'),
    path('projeto/editar/<int:id>/', views.projeto_detalhe_editar, name='projeto_editar'),
    path("cj20n/<int:id>/", views.cj20n, name="cj20n"),
    path("ztpcr001/<int:id>/", views.ztpcr001, name="ztpcr001"),
]
