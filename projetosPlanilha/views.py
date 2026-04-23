from django.shortcuts import render, redirect
from .models import Projetos
from .forms import ProjetoForm
from datetime import datetime
from .models import Projetos
from . import utils
from datetime import date
from django.core.paginator import Paginator


def planilha(request):
    #utils.atualizar_datas_sap()
    hoje = date.today()

    projetos_query = Projetos.objects.all()

    # =============================
    # FILTROS (GET)
    # =============================

    cliente = request.GET.get('cliente')
    pep = request.GET.get('pep')
    material = request.GET.get('material')
    modelo = request.GET.get('modelo')
    projetista = request.GET.get('projetista')
    produto = request.GET.get('produto')
    correntenominal = request.GET.get('in')
    uout = request.GET.get('uout')
    materialtrafo = request.GET.get('material_trafo')
    uin = request.GET.get('uin')
    idioma = request.GET.get('idioma')
    refrigeracao = request.GET.get('refrigeracao')
    protecao = request.GET.get('protecao')
    capacitor = request.GET.get('capacitor')
    celula = request.GET.get('celula')
    retificador = request.GET.get('retificador')
    filtro_saida = request.GET.get('filtro_saida')
    funcao_plc = request.GET.get('funcao_plc')
    fonte_comando = request.GET.get('fonte_comando')
    ups = request.GET.get('ups')
    rede = request.GET.get('rede')
    ihm = request.GET.get('ihm')
    transferencia = request.GET.get('transferencia')
    mestre = request.GET.get('mestre')
    certificacao = request.GET.get('certificacao')
    mecanica = request.GET.get('mecanica')
    cabos = request.GET.get('cabos')
    grau_protecao = request.GET.get('grau_protecao')
    abalo = request.GET.get('abalo')
    pintura = request.GET.get('pintura')

    if cliente:
        projetos_query = projetos_query.filter(cliente__icontains=cliente)

    if pep:
        projetos_query = projetos_query.filter(pep__icontains=pep)

    if material:
        projetos_query = projetos_query.filter(material__icontains=material)

    if modelo:
        projetos_query = projetos_query.filter(modelo__icontains=modelo)

    if projetista:
        projetos_query = projetos_query.filter(projetista__icontains=projetista)
        
    if produto:
        projetos_query = projetos_query.filter(dados_tecnicos__produto__icontains=produto)

    if correntenominal:
        projetos_query = projetos_query.filter(dados_tecnicos__correntenominal__icontains=correntenominal)

    if uout:
        projetos_query = projetos_query.filter(dados_tecnicos__uout__icontains=uout)

    if materialtrafo:
        projetos_query = projetos_query.filter(dados_tecnicos__materialtrafo__icontains=materialtrafo)

    if uin:
        projetos_query = projetos_query.filter(dados_tecnicos__uin__icontains=uin)

    if idioma:
        projetos_query = projetos_query.filter(dados_tecnicos__idioma__icontains=idioma)

    if refrigeracao:
        projetos_query = projetos_query.filter(dados_tecnicos__refrigeracao__icontains=refrigeracao)

    if protecao:
        projetos_query = projetos_query.filter(dados_tecnicos__protecaoentrada__icontains=protecao)

    if capacitor:
        projetos_query = projetos_query.filter(dados_tecnicos__tipocapacitor__icontains=capacitor)

    if celula:
        projetos_query = projetos_query.filter(dados_tecnicos__tipocelula__icontains=celula)

    if retificador:
        projetos_query = projetos_query.filter(dados_tecnicos__retificador__icontains=retificador)

    if filtro_saida:
        projetos_query = projetos_query.filter(dados_tecnicos__filtrosaida__icontains=filtro_saida)

    if funcao_plc:
        projetos_query = projetos_query.filter(dados_tecnicos__funcaoplc__icontains=funcao_plc)

    if fonte_comando:
        projetos_query = projetos_query.filter(dados_tecnicos__fontecomando__icontains=fonte_comando)

    if ups:
        projetos_query = projetos_query.filter(dados_tecnicos__ups__icontains=ups)

    if rede:
        projetos_query = projetos_query.filter(dados_tecnicos__redecomunicacao__icontains=rede)

    if ihm:
        projetos_query = projetos_query.filter(dados_tecnicos__ihm__icontains=ihm)

    if transferencia:
        projetos_query = projetos_query.filter(dados_tecnicos__transferencia__icontains=transferencia)

    if mestre:
        projetos_query = projetos_query.filter(dados_tecnicos__mestre_escravo__icontains=mestre)

    if certificacao:
        projetos_query = projetos_query.filter(dados_tecnicos__certificacao__icontains=certificacao)

    if mecanica:
        projetos_query = projetos_query.filter(dados_tecnicos__mecanica_especial__icontains=mecanica)

    if cabos:
        projetos_query = projetos_query.filter(dados_tecnicos__entrada_cabos__icontains=cabos)

    if grau_protecao:
        projetos_query = projetos_query.filter(dados_tecnicos__grau_protecao__icontains=grau_protecao)

    if abalo:
        projetos_query = projetos_query.filter(dados_tecnicos__abalo_sismico__icontains=abalo)

    if pintura:
        projetos_query = projetos_query.filter(dados_tecnicos__plano_pintura__icontains=pintura)

    projetos_query = projetos_query.distinct()

    # =============================
    # ORDENAÇÃO POR PRÓXIMA TAREFA
    # =============================

    projetos = []

    for projeto in projetos_query.prefetch_related('dados_tecnicos'):
        tarefa = projeto.proxima_tarefa()

        if tarefa:
            projeto._ordem_data = tarefa["data"]
        else:
            projeto._ordem_data = None

        dados = projeto.dados_tecnicos.first()

        projetos.append({
            "projeto": projeto,
            "dados": dados
        })
        
    # PAGINAÇÃO
    paginator = Paginator(projetos, 22)  # 20 tarefas por página

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)


    projetos.sort(
        key=lambda x: (x["projeto"]._ordem_data is None, x["projeto"]._ordem_data)
    )
   
    projetistas = Projetos.objects.values_list('projetista', flat=True).distinct()

    return render(request, 'planilha.html', {
        'projetos': page_obj,
        "page_obj": page_obj,
        "projetistas": projetistas,
    })
