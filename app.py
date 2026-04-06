import requests
from flask import Flask, render_template, request

app = Flask(__name__)

def get_address(cep):

    response = requests.get(f'https://viacep.com.br/ws/{cep}/json/')
    
    if response.status_code != 200:
        return "Erro ao buscar o endereço."
        
    return clean_json(response.json())

def clean_json(jsondict):

    res_dict = {}
    
    for chave, valor in jsondict.items():
        res_dict[chave] = valor
        
    return res_dict

@app.route('/', methods=['GET','POST'])
def show_address():

    cep_digitado = '01001000'

    if request.method == 'POST':
        cep_digitado = request.form.get('cep')

    resultado = get_address(cep_digitado)

    if isinstance(resultado, str):
        resultado = {}

    return render_template(
        "index.html", 
        cep=resultado.get('cep', 'CEP Inválido'), 
        logradouro=resultado.get('logradouro', '-'), 
        bairro=resultado.get('bairro', '-'), 
        localidade=resultado.get('localidade', '-'), 
        uf=resultado.get('uf', '-'), 
        ddd=resultado.get('ddd', '-'), 
        estado=resultado.get('estado', '-')
    )

if __name__ == "__main__":
    app.run(debug=True)