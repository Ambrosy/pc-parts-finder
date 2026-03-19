import requests

url = "https://lista.mercadolivre.com.br/rtx-4060"
pegar_dados_site = requests.get(url)
print(pegar_dados_site.text)
