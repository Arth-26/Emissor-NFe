import base64
import requests

from dotenv import load_dotenv
import os

load_dotenv()

# url_nfe = "https://gateway.apiserpro.serpro.gov.br"

# def gerar_token():
#     NF_CONSUMER_KEY = os.getenv("NF_CONSUMER_KEY")
#     NF_CONSUMER_SECRET = os.getenv("NF_CONSUMER_SECRET")

#     token_encode = base64.b64encode(bytes(f"{NF_CONSUMER_KEY}:{NF_CONSUMER_SECRET}", 'utf-8'))
#     token_decode = token_encode.decode()

#     url_request_token = f'{url_nfe}/token'
#     headers = {
#         "Authorization":f"Basic {token_decode}", 
#         "Content-Type":"application/x-www-form-urlencoded"
#     }

#     response = requests.post(
#         url_request_token,
#         data={"grant_type": "client_credentials"},
#         headers=headers
#     )

#     response_data = response.json()

#     new_access_token = response_data.get('access_token')

#     return new_access_token

# def requisita_xml_nfe(chave_acesso):
#     token = gerar_token()
#     request_nfe = f'{url_nfe}/consulta-nfe-df/api/v1/nfe/{chave_acesso}'

#     headers = {
#         "Authorization": f"Bearer {token}",
#         "Accept": "application/xml"
#     }

#     response_nfe = requests.get(
#         request_nfe,
#         headers=headers
#     )

#     nfe_data = response_nfe.text
#     return nfe_data



# chave_acesso = os.getenv('CHAVE_ACESSO_TESTE')
# xml_data = requisita_xml_nfe(chave_acesso)

danfe_url = 'https://consultadanfe.com/CDanfe/api_generate'

response = requests.post(
    danfe_url,
    data={'codigo_xml': xml_data},
    headers={'Content-Type': 'application/x-www-form-urlencoded'}
)

print(response.json())

if response.status_code == 200:
    response_json = response.json()
    data = response_json.get('data')

    if response_json.get('status') == 'success':
        pdf = base64.b64decode(data['pdf']['base64'])

        with open(data['pdf']['filename'], 'wb') as f:
            f.write(pdf)

        print(f"✅ PDF salvo: {data['pdf']['filename']}")
    else:
        print(f"❌ Erro da API: {response_json.get('message')}")
else:
    print(f"❌ Erro HTTP: {response.status_code}")
