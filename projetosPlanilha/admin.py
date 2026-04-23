from django.contrib import admin
from .models import Projetos, Arquivo, DadosTecnicos

class ArquivoInline(admin.TabularInline):
    model = Arquivo
    extra = 1

@admin.register(Projetos)
class ProjetosAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'pep', 'material', 'modelo')
    inlines = [ArquivoInline]  # 🔥 FALTOU ISSO

admin.site.register(Arquivo)

admin.site.register(DadosTecnicos)
