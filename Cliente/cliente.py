import requests

url = "http://127.0.0.1:8000/definir_projecao_reta"

parametros = {
    "x_a_reta": -5.0,
    "y_a_reta": 5.0,

    "x_b_reta": 5.0,
    "y_b_reta": 5.0,

    "project_xa": 0.0,
    "project_xb": 10.0,

    "project_ya": 0.0,
    "project_yb": 10.0
}

resposta = requests.get(url, params=parametros)

print(resposta.status_code)
print(resposta.text)
