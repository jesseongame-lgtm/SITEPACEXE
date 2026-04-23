from home.models import SecaoHome

def dados_globais(request):

    secoes = SecaoHome.objects.filter(ativo=True)

    return {
        "secoes": secoes
    }