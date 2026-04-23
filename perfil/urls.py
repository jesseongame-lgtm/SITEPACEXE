from django.urls import path, include
from . import views
urlpatterns = [
    path("projetista/<str:nome>/", views.perfilprojetista, name="perfilprojetista"),
]
