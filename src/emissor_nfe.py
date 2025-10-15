import os
import time
from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.common.by import By

load_dotenv()

login = str(os.getenv('MEU_CNPJ'))
password = str(os.getenv('SENHA'))

# Open Browser
browser = webdriver.Chrome()

# Access EmissorNacional site
browser.get('https://www.nfse.gov.br/EmissorNacional/Login')

# Log in process
login_field = browser.find_element(By.ID, 'Inscricao')
password_field = browser.find_element(By.ID, 'Senha')

login_field.send_keys(login)
time.sleep(1)
password_field.send_keys(password)
time.sleep(0.5)


submit_button_div = browser.find_element(By.CLASS_NAME, 'comandos')
submit_button = submit_button_div.find_element(By.TAG_NAME, 'button')

submit_button.click()
time.sleep(2)

#Access simplified issuance session
browser.get('https://www.nfse.gov.br/EmissorNacional/DPS/Simplificada')

client_data = str(os.getenv('CNPJ_CLIENTE'))
value = str(os.getenv('VALUE'))

# Get form fields
data_cliente_input = browser.find_element(By.ID, 'InscricaoCliente')
search_client = browser.find_element(By.ID, 'btn_InscricaoCliente_pesquisar')
service_select = browser.find_element(By.ID, 'IdServicoFavorito_chosen')
service_value = browser.find_element(By.ID, 'ValorServico')

# Fill form
data_cliente_input.send_keys(client_data)
search_client.click()
time.sleep(0.5)
service_select.click()
service_selected = service_select.find_element(By.XPATH, '//*[@id="IdServicoFavorito_chosen"]/div/ul/li[2]')
time.sleep(1)
service_selected.click()
time.sleep(0.5)
service_value.send_keys(value)

time.sleep(1)

emitir_button_div = browser.find_element(By.CLASS_NAME, 'comandos')
emitir_button = emitir_button_div.find_element(By.TAG_NAME, 'button')

emitir_button.click()
time.sleep(5)