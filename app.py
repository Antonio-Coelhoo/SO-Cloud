from flask import Flask, jsonify
import os
import platform
import psutil
import time

# APP exposto para gunicorn: gunicorn app:APP
APP = Flask(__name__)

# Variáveis / funções iniciadas conforme solicitado
def x_get_names():
    # coloque aqui os nomes completos dos integrantes (separados por " e ")
    return "Ana Silva e João das Couves"

def x_get_pid():
    return os.getpid()

def x_get_memory_mb():
    proc = psutil.Process(os.getpid())
    mem_bytes = proc.memory_info().rss
    mem_mb = mem_bytes / (1024 ** 2)
    return round(mem_mb, 2)

def x_get_cpu_percent():
    # medir uso da CPU do processo (pequeno intervalo para valor atual)
    proc = psutil.Process(os.getpid())
    # chamar uma vez para inicializar e depois com intervalo
    proc.cpu_percent(interval=None)
    time.sleep(0.1)
    cpu_pct = proc.cpu_percent(interval=None)
    return round(cpu_pct, 1)

def x_get_os():
    # tenta mostrar algo legível como "Linux (Ubuntu)" quando possível
    sys_name = platform.system()
    plat = platform.platform()
    return f"{sys_name} ({plat})"

@APP.route("/info")
def x_route_info():
    # Mostra apenas o nome dos integrantes (JSON)
    return jsonify({"Nome": x_get_names()})

@APP.route("/metricas")
def x_route_metricas():
    # Retorna JSON com PID, memória em MB, uso de CPU e sistema operacional
    data = {
        "Nome": x_get_names(),
        "PID": x_get_pid(),
        "Memória usada (MB)": x_get_memory_mb(),
        # rótulo com a subtituição solicitada (U -> V) já refletido no nome
        "CV": f"{x_get_cpu_percent()}%",
        "Sistema Operacional": x_get_os()
    }
    return jsonify(data)

if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
