import requests
from requests.auth import HTTPDigestAuth
from config import DEVICE_IP_BASE, DEVICE_USERNAME, DEVICE_PASSWORD

def adicionar_pessoa_no_dispositivo(aluno):
    """
    Adiciona um aluno no dispositivo Hikvision (DS-K1T671M-L)
    via ISAPI JSON — compatível com firmware 3.2.x.
    """
    url = f"http://{DEVICE_IP_BASE}/ISAPI/AccessControl/UserInfo/Record?format=json"
    auth = HTTPDigestAuth(DEVICE_USERNAME, DEVICE_PASSWORD)

    payload = {
        "UserInfo": {
            "employeeNo": str(aluno["id"]),
            "name": aluno["nome"],
            "userType": "normal",
            "gender": "male",
            "Valid": {
                "enable": True,
                "beginTime": "2024-01-01T00:00:00",
                "endTime": "2037-12-31T23:59:59"
            },

            "doorRight": "1",
            "RightPlanList": {
                "RightPlan": [
                    {"doorNo": 1, "planTemplateNo": 1}
                ]
            },
      
            "userVerifyMode": "face"
        }
    }

    try:
        response = requests.post(url, json=payload, auth=auth)
        if response.status_code == 200:
            print("✅ Usuário cadastrado com sucesso no dispositivo Hikvision.")
            return True
        else:
            print(f"❌ Falha ao cadastrar (HTTP {response.status_code}): {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Erro na comunicação com o dispositivo: {e}")
        return False


def verificar_foto_usuario(employee_no):
    """
    Verifica se o usuário (employeeNo) já tem uma face cadastrada no equipamento.
    Retorna True se existir face vinculada, False caso contrário.
    """
    url = f"http://{DEVICE_IP_BASE}/ISAPI/Intelligent/FDLib/FaceDataRecord/search"
    auth = HTTPDigestAuth(DEVICE_USERNAME, DEVICE_PASSWORD)

    # XML de busca (a API não aceita JSON para esse endpoint)
    xml_payload = f"""
    <FaceDataRecordSearchDescription version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
        <searchID>1</searchID>
        <searchResultPosition>0</searchResultPosition>
        <maxResults>5</maxResults>
        <faceLibType>blackFD</faceLibType>
        <FPID>{employee_no}</FPID>
    </FaceDataRecordSearchDescription>
    """.strip()

    headers = {"Content-Type": "application/xml", "Accept": "application/xml"}

    try:
        response = requests.post(url, data=xml_payload.encode("utf-8"), headers=headers, auth=auth)
        if response.status_code != 200:
            print(f"❌ Falha ao verificar foto (HTTP {response.status_code}): {response.text}")
            return False

        root = ET.fromstring(response.content)
        # Procura pela tag faceURL, que só aparece se houver imagem vinculada
        face_urls = root.findall(".//{http://www.hikvision.com/ver20/XMLSchema}faceURL")

        if face_urls:
            print(f"🧩 Foto encontrada para o usuário {employee_no}.")
            return True
        else:
            print(f"🕓 Nenhuma foto encontrada ainda para o usuário {employee_no}.")
            return False

    except Exception as e:
        print(f"⚠️ Erro ao verificar foto: {e}")
        return False