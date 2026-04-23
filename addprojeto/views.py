from django.shortcuts import render, redirect
from projetosPlanilha.models import Projetos
from django.contrib import messages

def addprojeto(request):

    if request.method == "POST":
        material = request.POST.get("material")
        pep = request.POST.get("pep")

        # 🔴 Verifica MATERIAL duplicado
        if material:
            if Projetos.objects.filter(material=material).exists():
                messages.error(request, "Já existe um projeto com esse MATERIAL.")
                return render(request, "addprojeto.html")

        # 🔴 Verifica PEP duplicado
        if pep:
            if Projetos.objects.filter(pep=pep).exists():
                messages.error(request, "Já existe um projeto com essa PEP.")
                return render(request, "addprojeto.html")

        # ✅ Criar projeto
        projeto = Projetos.objects.create(
            cliente=request.POST.get("cliente"),
            pep=pep,
            material=material,
            halb=request.POST.get("halb"),
            documento=request.POST.get("documento"),
            cjmecanico=request.POST.get("cjmecanico"),
            embalagem=request.POST.get("embalagem"),
            ov=request.POST.get("ov"),
            claim=request.POST.get("claim"),
            modelo=request.POST.get("modelo"),
            projetista=request.POST.get("projetista"),
            obs=request.POST.get("obs"),
        )

        return redirect("planilha")

    return render(request, "addprojeto.html")
