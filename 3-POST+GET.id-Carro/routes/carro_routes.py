from flask import Blueprint, request
from controllers.carro_controllers import get_carros, create_carro, get_carro_by_id, update_carro

carro_routes = Blueprint('carro_routes', __name__)

@carro_routes.route('/Carro', methods=['GET'])
def carros_get():
    return get_carros()

@carro_routes.route('/Carro/<int:carro_id>', methods=['GET'])
def carro_get_by_id(carro_id):
    return get_carro_by_id(carro_id)

@carro_routes.route('/Carro', methods=['POST'])
def carros_post():
    return create_carro(request.json)

@carro_routes.route('/Carro/<int:carro_id>', methods=['PUT'])
def carros_put(carro_id):
    return update_carro(carro_id, request.json)