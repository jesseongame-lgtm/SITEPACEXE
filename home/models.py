from django.db import models
from django.urls import reverse

class SecaoHome(models.Model):
    nome = models.CharField(max_length=100)

    # Se for URL externa
    url_externa = models.URLField(blank=True)

    # Se for URL interna (nome da rota Django)
    url_interna = models.CharField(max_length=100, blank=True)

    ordem = models.IntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ['ordem']

    def get_url(self):
        if self.url_externa:
            return self.url_externa
        if self.url_interna:
            return reverse(self.url_interna)
        return "#"

    def __str__(self):
        return self.nome