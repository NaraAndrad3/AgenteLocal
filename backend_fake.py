# fake_backend.py (Para simular o seu backend remoto)
from fastapi import FastAPI, UploadFile, File
import uvicorn
import shutil

app = FastAPI(title="Fake Hikvision Backend")

@app.get("/")
def read_root():
    return {"message": "Fake Backend running!"}

# Simula o endpoint que receberá a foto do sync_backend.py
@app.post("/api/alunos/{aluno_id}/foto")
async def receber_foto_aluno(aluno_id: str, foto: UploadFile = File(...)):
    """Simula o recebimento de uma foto do agente local."""
    
    print(f"--- FAKE BACKEND RECEBEU REQUISIÇÃO ---")
    print(f"Recebendo foto para o Aluno ID: {aluno_id}")
    print(f"Nome do arquivo recebido: {foto.filename}")
    print(f"Tamanho do arquivo recebido: {foto.size} bytes")

    # Opcional: Salvar a foto para verificação
    # with open(f"received_photo_{aluno_id}.jpg", "wb") as buffer:
    #     shutil.copyfileobj(foto.file, buffer)

    return {"status": "success", "message": f"Foto do aluno {aluno_id} recebida e processada."}

if __name__ == "__main__":
    # Comando para rodar: uvicorn fake_backend:app --reload --port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)