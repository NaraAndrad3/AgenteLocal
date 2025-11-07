import time
from agent import adicionar_pessoa_no_dispositivo, verificar_foto_usuario

def main():
    aluno = {
        "id": 123455,
        "nome": "João Silvaaa"
    }

    print("➡️ Cadastrando aluno no terminal...")
    if adicionar_pessoa_no_dispositivo(aluno):
        print("🕓 Aguardando captura de foto pelo terminal...")

        tentativas = 12  # 12 tentativas (uma por 10s → total 2 minutos)
        for t in range(tentativas):
            print(f"🔎 Tentativa {t+1}/{tentativas}")
            if verificar_foto_usuario(aluno["id"]):
                print("✅ Foto detectada no terminal! Usuário pronto para reconhecimento facial.")
                break
            time.sleep(10)
        else:
            print("⚠️ Tempo esgotado. Foto ainda não encontrada no terminal.")

if __name__ == "__main__":
    main()
