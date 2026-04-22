from models.carro_models import Carro
from db import db
import json
from flask import make_response, request

def get_carros():
    carros = Carro.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de carros.',
            'dados': [carro.json() for carro in carros]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def get_carro_by_id(carro_id):
    carro = Carro.query.get(carro_id)
    if carro:
        response = make_response(
            json.dumps({
                'mensagem': 'Carro encontrado.',
                'dados': carro.json()
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({'mensagem': 'Carro não encontrado.', 'dados': {}}, ensure_ascii=False),
            404
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    
def create_carro(carro_data):
    novo_carro = Carro(
        modelo=carro_data['modelo'],
        marca=carro_data['marca'],
        ano=carro_data['ano']
    )
    db.session.add(novo_carro)
    db.session.commit()
    response = make_response(
        json.dumps({
            'mensagem': 'Carro cadastrado com sucesso.',
            'carro': novo_carro.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def update_carro(carro_id,carro_data):
    carro = Carro.query.get(carro_id)

    if not carro:
        response = make_response(
            json.dumps({'mensagem': 'Carro não encontrado.'}, ensure_ascii=False),
            404
        )
        response.headers['content-Type'] = 'application/json'
        return response
    
    if not all(key in carro_data for key in ['modelo', 'marca', 'ano']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos, Modelo, marca e ano são obrigatório.'}, ensure_ascii=False),
            400
        )
        response.headers['content-Type'] = 'application/json'
    
    carro.modelo = carro_data['modelo']
    carro.marca = carro_data['marca']
    carro.ano = carro_data['ano']

    db.session.commit()

    response = make_response(
        json.dumps({
            'mensagem': 'Carro atualizado com sucesso.',
            'carro': carro.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['content-Type'] = 'application/json'
    return response
