from django.shortcuts import render, get_object_or_404, redirect
from projetosPlanilha.models import Projetos 
from django.contrib import messages
from django.http import HttpResponse
from projetosPlanilha.models import Projetos, DadosTecnicos


def projeto_detalhe(request, id):
    projeto = get_object_or_404(Projetos, id=id)

    dados = DadosTecnicos.objects.filter(projeto=projeto).first()

    return render(request, 'perfilProjeto.html', {
        'projeto': projeto,
        'dados': dados
    })
    
    
def projeto_detalhe_editar(request, id):
    projeto = get_object_or_404(Projetos, id=id)
    dados, created = DadosTecnicos.objects.get_or_create(projeto=projeto)

    if request.method == 'POST':

        # 🔴 SE CLICAR NA LIXEIRA (excluir)
        if 'excluir_projeto' in request.POST:
            projeto.delete()
            return redirect('planilha')
            
       # 📥 Pegando dados do formulário
        cliente = request.POST.get('cliente', '')
        pep = request.POST.get('pep', '')
        material = request.POST.get('material', '')
        halb = request.POST.get('halb', '')
        documento = request.POST.get('documento', '')
        cjmecanico = request.POST.get('cjmecanico', '')
        embalagem = request.POST.get('embalagem', '')
        ov = request.POST.get('ov', '')
        claim = request.POST.get('claim', '')
        modelo = request.POST.get('modelo', '')
        projetista = request.POST.get('projetista', '')
        obs = request.POST.get('obs', '')
            
            
        # 🔴 Verificar MATERIAL
        if material:
            if Projetos.objects.filter(material=material).exclude(id=projeto.id).exists():
                messages.error(request, "Já existe outro projeto com esse MATERIAL.")
                return render(request, "perfilProjetoEditor.html", {"projeto": projeto})

        # 🔴 Verificar PEP
        if pep:
            if Projetos.objects.filter(pep=pep).exclude(id=projeto.id).exists():
                messages.error(request, "Já existe outro projeto com essa PEP.")
                return render(request, "perfilProjetoEditor.html", {"projeto": projeto})


        # ✅ Atualizar projeto
        projeto.cliente = cliente
        projeto.pep = pep
        projeto.material = material
        projeto.halb = halb
        projeto.documento = documento
        projeto.cjmecanico = cjmecanico
        projeto.embalagem = embalagem
        projeto.ov = ov
        projeto.claim = claim
        projeto.modelo = modelo
        projeto.projetista = projetista
        projeto.obs = obs

        # 💾 CHECKLIST
        projeto.pco = 'pco' in request.POST
        projeto.pco_comentario = request.POST.get('pco_comentario', '')

        projeto.l120 = 'l120' in request.POST
        projeto.l120_comentario = request.POST.get('l120_comentario', '')

        projeto.l90 = 'l90' in request.POST
        projeto.l90_comentario = request.POST.get('l90_comentario', '')

        projeto.apt = 'apt' in request.POST
        projeto.apt_comentario = request.POST.get('apt_comentario', '')

        projeto.lom = 'lom' in request.POST
        projeto.lom_comentario = request.POST.get('lom_comentario', '')

        projeto.l60 = 'l60' in request.POST
        projeto.l60_comentario = request.POST.get('l60_comentario', '')

        projeto.l45 = 'l45' in request.POST
        projeto.l45_comentario = request.POST.get('l45_comentario', '')

        projeto.l30 = 'l30' in request.POST
        projeto.l30_comentario = request.POST.get('l30_comentario', '')

        projeto.prf = 'prf' in request.POST
        projeto.prf_comentario = request.POST.get('prf_comentario', '')
        
        
        projeto.pce = 'pce' in request.POST
        projeto.pce_comentario = request.POST.get('pce_comentario', '')

        projeto.afa = 'afa' in request.POST
        projeto.afa_comentario = request.POST.get('afa_comentario', '')

        # 🔥 ATUALIZA CHECKLIST PCO
        nova_lista_pco = []
        for i, item in enumerate(projeto.pco_checklist):
            marcado = f"pco_item_{i}" in request.POST
            nova_lista_pco.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.pco_checklist = nova_lista_pco
        
        
        nova_lista_l120 = []
        for i, item in enumerate(projeto.l120_checklist):
            marcado = f"l120_item_{i}" in request.POST
            nova_lista_l120.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.l120_checklist = nova_lista_l120
        
        
        nova_lista_l90 = []
        for i, item in enumerate(projeto.l90_checklist):
            marcado = f"l90_item_{i}" in request.POST
            nova_lista_l90.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.l90_checklist = nova_lista_l90

        nova_lista_apt = []
        for i, item in enumerate(projeto.apt_checklist):
            marcado = f"apt_item_{i}" in request.POST
            nova_lista_apt.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.apt_checklist = nova_lista_apt
        
        
        nova_lista_lom = []
        for i, item in enumerate(projeto.lom_checklist):
            marcado = f"lom_item_{i}" in request.POST
            nova_lista_lom.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.lom_checklist = nova_lista_lom
        
 
        nova_lista_l60 = []
        for i, item in enumerate(projeto.l60_checklist):
            marcado = f"l60_item_{i}" in request.POST
            nova_lista_l60.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.l60_checklist = nova_lista_l60
        
        
        nova_lista_l45 = []
        for i, item in enumerate(projeto.l45_checklist):
            marcado = f"l45_item_{i}" in request.POST
            nova_lista_l45.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.l45_checklist = nova_lista_l45
        
        
        nova_lista_l30 = []
        for i, item in enumerate(projeto.l30_checklist):
            marcado = f"l30_item_{i}" in request.POST
            nova_lista_l30.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.l30_checklist = nova_lista_l30
        
        
        nova_lista_prf = []
        for i, item in enumerate(projeto.prf_checklist):
            marcado = f"prf_item_{i}" in request.POST
            nova_lista_prf.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.prf_checklist = nova_lista_prf


        nova_lista_pce = []
        for i, item in enumerate(projeto.pce_checklist):
            marcado = f"pce_item_{i}" in request.POST
            nova_lista_pce.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.pce_checklist = nova_lista_pce


        nova_lista_afa = []
        for i, item in enumerate(projeto.afa_checklist):
            marcado = f"afa_item_{i}" in request.POST
            nova_lista_afa.append({
                "nome": item["nome"],
                "feito": marcado
            })
        projeto.afa_checklist = nova_lista_afa
        
        dados.regiao = request.POST.get('regiao', '')
        dados.produto = request.POST.get('produto', '')
        dados.correntenominal = request.POST.get('correntenominal', '')
        dados.uout = request.POST.get('uout', '')
        dados.materialtrafo = request.POST.get('materialtrafo', '')
        dados.uin = request.POST.get('uin', '')
        dados.idioma = request.POST.get('idioma', '')
        dados.refrigeracao = request.POST.get('refrigeracao', '')
        dados.protecaoentrada = request.POST.get('protecaoentrada', '')
        dados.tipocapacitor = request.POST.get('tipocapacitor', '')
        dados.tipocelula = request.POST.get('tipocelula', '')
        dados.retificador = request.POST.get('retificador', '')
        dados.filtrosaida = request.POST.get('filtrosaida', '')
        dados.funcaoplc = request.POST.get('funcaoplc', '')
        dados.fontecomando = request.POST.get('fontecomando', '')
        dados.ups = request.POST.get('ups', '')
        dados.redecomunicacao = request.POST.get('redecomunicacao', '')
        dados.ihm = request.POST.get('ihm', '')
        dados.transferencia = request.POST.get('transferencia', '')
        dados.mestre_escravo = request.POST.get('mestre_escravo', '')
        dados.certificacao = request.POST.get('certificacao', '')
        dados.mecanica_especial = request.POST.get('mecanica_especial', '')
        dados.entrada_cabos = request.POST.get('entrada_cabos', '')
        dados.grau_protecao = request.POST.get('grau_protecao', '')
        dados.abalo_sismico = request.POST.get('abalo_sismico', '')
        dados.plano_pintura = request.POST.get('plano_pintura', '')

        dados.save()

        projeto.save()

        return redirect('projeto_detalhe', id=projeto.id)

    return render(request, 'perfilProjetoEditor.html', {
        'projeto': projeto,
        'dados': dados  # ⚠️ ISSO TEM QUE EXISTIR
    })


def cj20n(request, id):

    projeto = Projetos.objects.get(id=id)
    pep = projeto.pep

    vbs = f'''If Not IsObject(application) Then
   Set SapGuiAuto  = GetObject("SAPGUI")
   Set application = SapGuiAuto.GetScriptingEngine
End If
If Not IsObject(connection) Then
   Set connection = application.Children(0)
End If
If Not IsObject(session) Then
   Set session    = connection.Children(0)
End If
If IsObject(WScript) Then
   WScript.ConnectObject session,     "on"
   WScript.ConnectObject application, "on"
End If

session.findById("wnd[0]").maximize
session.findById("wnd[0]/tbar[0]/okcd").text = "/ncj20n"
session.findById("wnd[0]").sendVKey 0
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[1]/shell/shellcont[1]/shell").topNode = "         23"
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[0]/shell/shellcont[0]/shell").pressButton "OPEN"
session.findById("wnd[1]/usr/ctxtCNPB_W_ADD_OBJ_DYN-PRPS_EXT").text = "{pep}"
session.findById("wnd[1]/usr/ctxtCNPB_W_ADD_OBJ_DYN-PRPS_EXT").setFocus
session.findById("wnd[1]/usr/ctxtCNPB_W_ADD_OBJ_DYN-PRPS_EXT").caretPosition = 14
session.findById("wnd[1]/tbar[0]/btn[0]").press
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[0]/shell/shellcont[1]/shell").expandNode "000002"
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[0]/shell/shellcont[1]/shell").topNode = "000001"
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[0]/shell/shellcont[1]/shell").expandNode "000003"
session.findById("wnd[0]/shellcont/shellcont/shell/shellcont[0]/shell/shellcont[1]/shell").topNode = "000001"

' Auto destruir o script
Set fso = CreateObject("Scripting.FileSystemObject")
fso.DeleteFile WScript.ScriptFullName
'''
    response = HttpResponse(vbs, content_type="text/plain")
    response['Content-Disposition'] = f'attachment; filename="CJ20N_{pep}.vbs"'

    return response
    
def ztpcr001(request, id):

    projeto = Projetos.objects.get(id=id)
    pep = projeto.pep

    vbs = f'''If Not IsObject(application) Then
       Set SapGuiAuto  = GetObject("SAPGUI")
       Set application = SapGuiAuto.GetScriptingEngine
    End If
    If Not IsObject(connection) Then
       Set connection = application.Children(0)
    End If
    If Not IsObject(session) Then
       Set session    = connection.Children(0)
    End If
    If IsObject(WScript) Then
       WScript.ConnectObject session,     "on"
       WScript.ConnectObject application, "on"
    End If
    session.findById("wnd[0]").maximize
    session.findById("wnd[0]/tbar[0]/okcd").text = "/nztpcr001"
    session.findById("wnd[0]").sendVKey 0
    session.findById("wnd[0]/usr/ctxtZTBPCR_001H-ID_PROCESSO").caretPosition = 0
    session.findById("wnd[0]").sendVKey 4
    session.findById("wnd[1]/usr/tabsG_SELONETABSTRIP/tabpTAB003/ssubSUBSCR_PRESEL:SAPLSDH4:0220/sub:SAPLSDH4:0220/ctxtG_SELFLD_TAB-LOW[2,24]").text = "{pep}"
    session.findById("wnd[1]/usr/tabsG_SELONETABSTRIP/tabpTAB003/ssubSUBSCR_PRESEL:SAPLSDH4:0220/sub:SAPLSDH4:0220/ctxtG_SELFLD_TAB-LOW[2,24]").setFocus
    session.findById("wnd[1]/usr/tabsG_SELONETABSTRIP/tabpTAB003/ssubSUBSCR_PRESEL:SAPLSDH4:0220/sub:SAPLSDH4:0220/ctxtG_SELFLD_TAB-LOW[2,24]").caretPosition = 14
    session.findById("wnd[1]/tbar[0]/btn[0]").press
    session.findById("wnd[1]/usr/lbl[1,3]").caretPosition = 7
    session.findById("wnd[1]").sendVKey 2
    session.findById("wnd[0]/usr/ctxtZTBPCR_001H-TP_PROCESSO").text = "PS300"
    session.findById("wnd[0]/usr/ctxtZTBPCR_001H-TP_PROCESSO").setFocus
    session.findById("wnd[0]/usr/ctxtZTBPCR_001H-TP_PROCESSO").caretPosition = 5
    session.findById("wnd[0]/tbar[1]/btn[16]").press
    session.findById("wnd[0]/usr/tabsC_TABSTRIP/tabpTAB0200").select
    session.findById("wnd[0]/usr/tabsC_TABSTRIP/tabpTAB0200/ssubTABSTRIP_TAB_REF1:SAPMZPCR_001:0200/cntlC_TAB0200/shellcont/shell/shellcont[1]/shell[1]").topNode = "          2"

    Set fso = CreateObject("Scripting.FileSystemObject")
    fso.DeleteFile WScript.ScriptFullName
    '''
    response = HttpResponse(vbs, content_type="text/plain")
    response['Content-Disposition'] = f'attachment; filename="ZTPCR001_{pep}.vbs"'

    return response
    