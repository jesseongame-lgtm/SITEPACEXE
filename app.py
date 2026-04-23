import webview
import threading
import os
import sys
import time

# HTML loading
html_loading = """
<html>
<body style="display:flex;justify-content:center;align-items:center;height:100vh;background:#111;color:#fff;">
<h2>🚀 Abrindo...</h2>
</body>
</html>
"""

# caminho
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

def start_django():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pac.settings')

    import django
    django.setup()

    from django.core.management import call_command
    call_command('migrate', interactive=False)

    from django.core.wsgi import get_wsgi_application
    from waitress import serve

    application = get_wsgi_application()
    serve(application, host='127.0.0.1', port=8000)


def wait_server(window):
    import requests

    while True:
        try:
            requests.get("http://127.0.0.1:8000")
            break
        except:
            time.sleep(0.3)

    window.load_url("http://127.0.0.1:8000")


# 🔥 cria janela primeiro
window = webview.create_window("PROJETOS", html=html_loading)

# 🔥 inicia tudo antes do start
threading.Thread(target=start_django, daemon=True).start()
threading.Thread(target=wait_server, args=(window,), daemon=True).start()

# 🔥 inicia UI (uma única vez)
webview.start(gui='edgechromium', private_mode=False)