from flask import Flask, jsonify
from dateutil.relativedelta import relativedelta
from datetime import datetime
from flask_pydantic_spec import FlaskPydanticSpec
app = Flask(__name__)
spec = FlaskPydanticSpec('flask',
                         title='First API - SENAI',
                         version='1.0.0')

spec.register(app)


@app.route("/")
def home():
    return "<h1>Hello, World!</h1>"

@app.route("/validade/<quantidade>/<unidade>")
def validade(quantidade, unidade):
    quantidade = int(quantidade)
    data_atual = datetime.now()
    vencimento = data_atual

    if unidade == 'days':
        vencimento = data_atual + relativedelta(days=quantidade)
    elif unidade == 'weeks':
        vencimento = data_atual + relativedelta(weeks=quantidade)
    elif unidade == 'months':
        vencimento = data_atual + relativedelta(months=quantidade)
    elif unidade == 'years':
        vencimento = data_atual + relativedelta(years=quantidade)

    return jsonify({
        "Data_de_cadastro": data_atual.strftime('%d/%m/%Y'),
        "Prazo_de_validade": f"{quantidade} {unidade}",
        "Vencimento": vencimento.strftime('%d/%m/%Y'),
    })


if __name__ == '__main__':
    app.run(debug=True)