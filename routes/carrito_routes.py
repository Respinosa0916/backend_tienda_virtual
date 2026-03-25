from flask import Blueprint, request, jsonify
from services.carrito_service import CarritoService
from flask_jwt_extended import jwt_required, get_jwt_identity

carrito_bp = Blueprint('carrito', __name__)

@carrito_bp.route('/', methods=['GET'])
@jwt_required()
def get_carrito():
    user_id = get_jwt_identity()
    result = CarritoService.get_carrito(user_id)
    return jsonify({'success': True, 'data': result}), 200

@carrito_bp.route('/agregar', methods=['POST'])
@jwt_required()
def add_to_carrito():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if 'id_juego' not in data:
        return jsonify({'success': False, 'message': 'Falta id_juego'}), 400
        
    cantidad = data.get('cantidad', 1)
    
    result = CarritoService.add_item(user_id, data['id_juego'], cantidad)
    
    if result.get('success'):
        return jsonify(result), 200
    return jsonify(result), 400

@carrito_bp.route('/remover/<int:id_juego>', methods=['DELETE'])
@jwt_required()
def remove_from_carrito(id_juego):
    user_id = get_jwt_identity()
    result = CarritoService.remove_item(user_id, id_juego)
    
    if result.get('success'):
        return jsonify(result), 200
    return jsonify(result), 400

@carrito_bp.route('/vaciar', methods=['DELETE'])
@jwt_required()
def clear_carrito():
    user_id = get_jwt_identity()
    result = CarritoService.clear_carrito(user_id)
    
    if result.get('success'):
        return jsonify(result), 200
    return jsonify(result), 400
