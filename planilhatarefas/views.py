from django.shortcuts import render, redirect
from projetosPlanilha.models import Projetos
from projetosPlanilha.forms import ProjetoForm
from datetime import datetime
from projetosPlanilha.models import Projetos
from projetosPlanilha import utils
from datetime import date, timedelta
from django.core.paginator import Paginator
from projetosPlanilha import utils
from django.core.mail import send_mail
from home.models import SecaoHome

def recarregar_projetos(request):
    utils.atualizar_datas_sap()
    return redirect("planilhatarefas")

def planilhatarefas(request):

    projetos = Projetos.objects.all()
    secoes = SecaoHome.objects.filter(ativo=True)

    # =============================
    # FILTROS
    # =============================

    cliente = request.GET.get("cliente")
    pep = request.GET.get("pep")
    modelo = request.GET.get("modelo")
    projetista = request.GET.get("projetista")

    if cliente:
        projetos = projetos.filter(cliente__icontains=cliente)

    if pep:
        projetos = projetos.filter(pep__icontains=pep)

    if modelo:
        projetos = projetos.filter(modelo__icontains=modelo)

    if projetista:
        projetos = projetos.filter(projetista__icontains=projetista)

    # =============================
    # GERAR LISTA DE TAREFAS
    # =============================

    tarefas = []

    for projeto in projetos:

        etapas = [
            ("PCO", projeto.pco, projeto.pco_status, projeto.pco_data),
            ("L120", projeto.l120, projeto.l120_status, projeto.l120_data),
            ("L90", projeto.l90, projeto.l90_status, projeto.l90_data),
            ("APT", projeto.apt, projeto.apt_status, projeto.apt_data),
            ("LOM", projeto.lom, projeto.lom_status, projeto.lom_data),
            ("L60", projeto.l60, projeto.l60_status, projeto.l60_data),
            ("L45", projeto.l45, projeto.l45_status, projeto.l45_data),
            ("L30", projeto.l30, projeto.l30_status, projeto.l30_data),
            ("PRF", projeto.prf, projeto.prf_status, projeto.prf_data),
            ("PCE", projeto.pce, projeto.pce_status, projeto.pce_data),
            ("AFA", projeto.afa, projeto.afa_status, projeto.afa_data),
        ]

        for nome, feito, status, data in etapas:

            if not feito:

                tarefas.append({
                    "id": projeto.id,
                    "cliente": projeto.cliente,
                    "pep": projeto.pep,
                    "modelo": projeto.modelo,
                    "projetista": projeto.projetista,
                    "pepista": projeto.pepista,
                    "etapa": nome,
                    "status": status,
                    "data": data,
                })

    # =============================
    # ORDENAR POR DATA
    # =============================

    tarefas.sort(
        key=lambda t: (t["data"] is None, t["data"])
    )

    # =============================
    # FILTROS NAS TAREFAS
    # =============================

    cliente_filtro = request.GET.get("cliente")
    pep_filtro = request.GET.get("pep")
    modelo_filtro = request.GET.get("modelo")
    tarefa_filtro = request.GET.get("tarefa")
    status_filtro = request.GET.get("status")
    data_filtro = request.GET.get("data")
    projetista_filtro = request.GET.get("projetista")


    if cliente_filtro:
        tarefas = [
            t for t in tarefas
            if t["cliente"] and cliente_filtro.lower() in t["cliente"].lower()
        ]

    if pep_filtro:
        tarefas = [
            t for t in tarefas
            if t["pep"] and pep_filtro.lower() in t["pep"].lower()
        ]

    if modelo_filtro:
        tarefas = [
            t for t in tarefas
            if t["modelo"] and modelo_filtro.lower() in t["modelo"].lower()
        ]

    if tarefa_filtro:
        tarefas = [
            t for t in tarefas
            if t["etapa"] and tarefa_filtro.lower() in t["etapa"].lower()
        ]

    if status_filtro:
        tarefas = [
            t for t in tarefas
            if t["status"] and status_filtro.lower() in t["status"].lower()
        ]

    if data_filtro:
        tarefas = [
            t for t in tarefas
            if t["data"] and data_filtro in str(t["data"])
        ]

    if projetista_filtro:
        tarefas = [
            t for t in tarefas
            if t["projetista"] and projetista_filtro.lower() in t["projetista"].lower()
        ]
        
    # PAGINAÇÃO
    paginator = Paginator(tarefas, 20)  # 20 tarefas por página

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)
    hoje = date.today()
    semana = hoje + timedelta(days=7)

    return render(request, "planilhaTarefas.html", {
        "tarefas": page_obj,
        "hoje": hoje,
        "semana": semana,
        "page_obj": page_obj,
        "secoes": secoes
    })
    