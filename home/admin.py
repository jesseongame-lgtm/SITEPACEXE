from django.contrib import admin
from .models import SecaoHome  # importa do models.py

@admin.register(SecaoHome)
class SecaoHomeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo_link', 'ordem', 'ativo')
    list_editable = ('ordem', 'ativo')

    def tipo_link(self, obj):
        if obj.url_externa:
            return "Externo"
        if obj.url_interna:
            return "Interno"
        return "Não definido"

    tipo_link.short_description = "Tipo de Link"