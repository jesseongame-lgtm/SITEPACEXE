from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('planilha/', include('projetosPlanilha.urls')),
    path('', include('perfilProjeto.urls')),
    path('addprojeto/', include('addprojeto.urls')),
    path('', include('home.urls')),
    path('', include('planilhatarefas.urls')),
    path('', include('perfil.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
