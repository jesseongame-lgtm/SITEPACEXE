from datetime import datetime
from .models import Projetos
import win32com.client
import win32clipboard
import win32con
import time
import pythoncom


def dadosSap():
    try:
        pythoncom.CoInitialize()

        SapGuiAuto = win32com.client.GetObject("SAPGUI")
        application = SapGuiAuto.GetScriptingEngine
        connection = application.Children(0)
        session = connection.Children(0)

        session.findById("wnd[0]").maximize()

        session.findById("wnd[0]/tbar[0]/okcd").text = "/nCM07"
        session.findById("wnd[0]").sendVKey(0)
        time.sleep(1)

        session.findById("wnd[1]/usr/ctxtRC65A-PROFIL_ID").text = "ZPS_001"
        session.findById("wnd[1]/tbar[0]/btn[0]").press()
        time.sleep(1)

        session.findById("wnd[0]/usr/txt[35,3]").text = "04030115"
        session.findById("wnd[0]").sendVKey(0)

        session.findById("wnd[0]/tbar[1]/btn[6]").press()
        time.sleep(1)

        session.findById("wnd[0]/tbar[1]/btn[20]").press()
        time.sleep(1)

        session.findById(
            "wnd[1]/usr/subSUBSCREEN_STEPLOOP:SAPLSPO5:0150/"
            "sub:SAPLSPO5:0150/radSPOPLI-SELFLAG[4,0]"
        ).select()

        session.findById("wnd[1]/tbar[0]/btn[0]").press()
        time.sleep(1)

        win32clipboard.OpenClipboard()
        data = win32clipboard.GetClipboardData(win32con.CF_TEXT)
        win32clipboard.CloseClipboard()

        texto = data.decode("latin-1")
        linhas = texto.splitlines()

        dados = []

        for linha in linhas:
            if not linha.strip().startswith("|"):
                continue

            partes = [p.strip() for p in linha.split("|")]
            
            # Remove o primeiro e último se forem vazios por causa do "|" inicial/final
            if partes and partes[0] == "":
                partes = partes[1:]
            if partes and partes[-1] == "":
                partes = partes[:-1]

            cliente = partes[4]
            pep = partes[3]
            modelo = partes[10]
            tarefa = None
            data_convertida = None
            status = partes[10]
            pepista = partes[12]

            for campo in partes:

                try:
                    data_convertida = datetime.strptime(campo, "%d.%m.%Y").date()
                    continue
                except:
                    pass

                if any(x in campo for x in ["PCO", "L120", "L090", "APT", "LOM", "L060", "L045", "L030", "PRF", "PCE", "AFA"]):
                    tarefa = campo

                if any(x in campo for x in ["ABER", "LIB", "CNPA"]):
                    status = campo


            if pep and tarefa:
                dados.append({
                    "cliente": cliente,
                    "pep": pep,
                    "modelo": modelo,
                    "tarefa": tarefa,
                    "data": data_convertida,
                    "status": status,
                    "pepista": pepista
                })
        print(dados)
        return dados



    except Exception as e:
        print("Erro:", e)
        return []



def atualizar_datas_sap():
    lista = dadosSap()

    # 🔥 1. Marca tudo como concluído
    Projetos.objects.all().update(
        pco=True,
        l120=True,
        l90=True,
        apt=True,
        lom=True,
        l60=True,
        l45=True,
        l30=True,
        prf=True,
        pce=True,
        afa=True
    )

    # 🔹 Mapeamento de tarefas
    tarefas_map = {
        "pco": "pco",
        "l120": "l120",
        "l090": "l90",
        "apt": "apt",
        "lom": "lom",
        "l060": "l60",
        "l045": "l45",
        "l030": "l30",
        "prf": "prf",
        "pce": "pce",
        "afa": "afa",
    }

    # 🔥 2. Processa planilha (pendentes → False)
    for item in lista:
        cliente = item["cliente"]
        pep = item["pep"]
        modelo = item["modelo"]
        tarefa = item["tarefa"].lower()
        data_convertida = item["data"]
        status = item["status"]
        pepista = item["pepista"]

        # 🔹 cria se não existir
        projeto, _ = Projetos.objects.get_or_create(pep=pep)

        # 🔹 preenche dados básicos (se vier vazio)
        if not projeto.cliente:
            projeto.cliente = cliente

        if not projeto.modelo:
            projeto.modelo = modelo

        if pepista:
            projeto.pepista = pepista

        # 🔹 identifica tarefa
        for chave, campo in tarefas_map.items():
            if chave in tarefa:

                # ❌ está na planilha → pendente
                setattr(projeto, campo, False)

                # 🔹 atualiza data e status
                if data_convertida:
                    setattr(projeto, f"{campo}_data", data_convertida)

                setattr(projeto, f"{campo}_status", status)

        projeto.save()
        
