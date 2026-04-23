import win32com.client
import win32clipboard
import win32con
import time

def dadosSap():
    try:
        SapGuiAuto = win32com.client.GetObject("SAPGUI")
        application = SapGuiAuto.GetScriptingEngine
        connection = application.Children(0)
        session = connection.Children(0)

        # Maximiza
        session.findById("wnd[0]").maximize()

        # Vai para CM07
        session.findById("wnd[0]/tbar[0]/okcd").text = "/nCM07"
        session.findById("wnd[0]").sendVKey(0)

        time.sleep(2)

        # Preenche o perfil
        session.findById("wnd[1]/usr/ctxtRC65A-PROFIL_ID").text = "ZPS_001"
        session.findById("wnd[1]/tbar[0]/btn[0]").press()

        time.sleep(1)

        # Preenche campo
        session.findById("wnd[0]/usr/txt[35,3]").text = "04030115"
        session.findById("wnd[0]").sendVKey(0)

        # Executa
        session.findById("wnd[0]/tbar[1]/btn[6]").press()

        print("CM07 executada com sucesso!")

        time.sleep(3)

        # Exportar
        session.findById("wnd[0]/tbar[1]/btn[20]").press()
        time.sleep(1)

        session.findById(
            "wnd[1]/usr/subSUBSCREEN_STEPLOOP:SAPLSPO5:0150/"
            "sub:SAPLSPO5:0150/radSPOPLI-SELFLAG[4,0]"
        ).select()

        session.findById("wnd[1]/tbar[0]/btn[0]").press()

        time.sleep(1)

        # Lê clipboard
        win32clipboard.OpenClipboard()
        data = win32clipboard.GetClipboardData(win32con.CF_TEXT)
        win32clipboard.CloseClipboard()

        texto = data.decode("latin-1")
        linhas = texto.splitlines()

        dados = []

        for linha in linhas:
            if linha.strip().startswith("|20."):  # pega só linhas de datas (registros reais)
                partes = linha.split("|")
                
                # Remove espaços extras
                partes = [p.strip() for p in partes if p.strip() != ""]
                
                dados.append(partes)

        print("\nRegistros encontrados:\n")

        for registro in dados:
            print(registro)
        return dados

    except Exception as e:
        print("Erro:", e)

dadosSap()
