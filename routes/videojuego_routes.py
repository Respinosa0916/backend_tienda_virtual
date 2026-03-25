from flask import Blueprint, request, jsonify
from services.videojuego_service import VideojuegoService
from flask_jwt_extended import jwt_required, get_jwt_identity

videojuego_bp = Blueprint('videojuegos', __name__)

@videojuego_bp.route('/', methods=['GET'])
def get_videojuegos():
    categoria_id = request.args.get('categoria_id')
    plataforma_id = request.args.get('plataforma_id')
    
    juegos = VideojuegoService.get_all(categoria_id=categoria_id, plataforma_id=plataforma_id)
    return jsonify({'success': True, 'data': juegos}), 200

@videojuego_bp.route('/<int:id_juego>', methods=['GET'])
def get_videojuego(id_juego):
    juego = VideojuegoService.get_by_id(id_juego)
    if not juego:
        return jsonify({'success': False, 'message': 'Juego no encontrado'}), 404
        
    return jsonify({'success': True, 'data': juego}), 200

@videojuego_bp.route('/', methods=['POST'])
@jwt_required()
def create_videojuego():
    # Additional logic needed here to authorize only sellers/admins could be added
    
    data = request.get_json()
    result = VideojuegoService.create(data)
    
    if result.get('success'):
        return jsonify(result), 201
    return jsonify(result), 400

@videojuego_bp.route('/<int:id_juego>', methods=['PUT', 'PATCH'])
@jwt_required()
def update_videojuego(id_juego):
    # Additional logic needed here to authorize only sellers/admins could be added
    
    data = request.get_json()
    result = VideojuegoService.update(id_juego, data)
    
    if result.get('success'):
        return jsonify(result), 200
    return jsonify(result), 400

@videojuego_bp.route('/<int:id_juego>', methods=['DELETE'])
@jwt_required()
def delete_videojuego(id_juego):
    # Additional logic needed here to authorize only sellers/admins could be added
    
    result = VideojuegoService.delete(id_juego)
    
    if result.get('success'):
        return jsonify(result), 200
    return jsonify(result), 400
