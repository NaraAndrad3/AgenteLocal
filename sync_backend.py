# sync_backend.py
import requests
from config import BACKEND_URL

def enviar_foto_backend(foto_data, aluno_id):
    """Envia a foto capturada para o backend"""
    response = requests.post(
        BACKEND_URL.format(aluno_id), 
        files={'foto': foto_data}
    )
    
    if response.status_code == 200:
        print("Foto sincronizada com sucesso!")
    else:
        print(f"Falha ao sincronizar a foto: {response.status_code}")
