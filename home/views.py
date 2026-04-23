from django.shortcuts import render
from .models import SecaoHome

def home(request):
    secoes = SecaoHome.objects.filter(ativo=True)
    return render(request, 'home.html', {'secoes': secoes})