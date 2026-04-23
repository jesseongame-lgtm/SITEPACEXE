from django.shortcuts import render
from django.db.models import Avg
from projetosPlanilha.models import Projetos
from django.core.paginator import Paginator


def perfilprojetista(request, nome):

    projetos_query = Projetos.objects.filter(projetista__iexact=nome)

    # filtros da pesquisa
    cliente = request.GET.get("cliente")
    pep = request.GET.get("pep")
    material = request.GET.get("material")
    modelo = request.GET.get("modelo")

    if cliente:
        projetos_query = projetos_query.filter(cliente__icontains=cliente)

    if pep:
        projetos_query = projetos_query.filter(pep__icontains=pep)

    if material:
        projetos_query = projetos_query.filter(material__icontains=material)

    if modelo:
        projetos_query = projetos_query.filter(modelo__icontains=modelo)


    projetos = []

    for projeto in projetos_query:

        tarefa = projeto.proxima_tarefa()

        if tarefa:
            projeto._ordem_data = tarefa["data"]
        else:
            projeto._ordem_data = None

        projetos.append(projeto)

    projetos.sort(
        key=lambda x: (x._ordem_data is None, x._ordem_data)
    )

    total = len(projetos)

    concluidos = 0
    andamento = 0

    for p in projetos:
        if p.progresso() == 100:
            concluidos += 1
        else:
            andamento += 1
            
    tarefas_andamento = {
        "PCO": projetos_query.filter(pco=False).count(),
        "PRF": projetos_query.filter(prf=False).count(),
        "PCE": projetos_query.filter(pce=False).count(),
    }


    # PAGINAÇÃO
    paginator = Paginator(projetos, 10)  # 20 projetos por página
    page = request.GET.get("page")
    page_obj = paginator.get_page(page)

    return render(request, "perfilprojetista.html", {
        "nome": nome,
        "projetos": page_obj,  # importante
        "page_obj": page_obj,  # necessário para o base.html
        "total": total,
        "concluidos": concluidos,
        "andamento": andamento,
        "tarefas_andamento": tarefas_andamento
    })