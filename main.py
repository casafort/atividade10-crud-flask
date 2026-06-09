from flask import Flask, make_response, jsonify, request
from bd import carros

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

@app.route('/carros', methods=['GET'])
def get_carros():
    return make_response(jsonify(mensagem='lista de carros', dados=carros))

@app.route('/carros', methods=['POST'])
def create_carro():
    carro = request.json
    carros.append(carro)
    return make_response(jsonify(mensagem='carro cadastrado com sucesso', carro=carro))

@app.route('/carros/<int:id>', methods=['PUT'])
def update_carro(id):
    carro_alterado = request.json
    for indice, carro in enumerate(carros):
        if carro.get('id') == id:
            carros[indice].update(carro_alterado)
            return make_response(jsonify(mensagem='carro atualizado com sucesso', carro=carros[indice]))
    return make_response(jsonify(mensagem='carro não encontrado'), 404)

@app.route('/carros/<int:id>', methods=['DELETE'])
def delete_carro(id):
    for indice, carro in enumerate(carros):
        if carro.get('id') == id:
            del carros[indice]
            return make_response(jsonify(mensagem='carro deletado com sucesso'))
    return make_response(jsonify(mensagem='carro não encontrado'), 404)

if __name__ == '__main__':
    app.run(debug=True)
