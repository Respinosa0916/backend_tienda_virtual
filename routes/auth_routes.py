from flask import Blueprint, request, jsonify
from services.auth_service import AuthService
from flask_jwt_extended import jwt_required, get_jwt_identity

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Basic validation
    if not all(k in data for k in ("nombre", "email", "contrasena")):
        return jsonify({'success': False, 'message': 'Faltan campos requeridos (nombre, email, contrasena)'}), 400
        
    result, status_code = AuthService.register_user(
        nombre=data['nombre'],
        email=data['email'],
        contrasena=data['contrasena'],
        rol=data.get('rol', 'cliente')
    )
    
    return jsonify(result), status_code

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not all(k in data for k in ("email", "contrasena")):
        return jsonify({'success': False, 'message': 'Faltan campos requeridos (email, contrasena)'}), 400
        
    result, status_code = AuthService.login(
        email=data['email'],
        contrasena=data['contrasena']
    )
    
    return jsonify(result), status_code

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    current_user_id = get_jwt_identity()
    # Should ideally use a service method to get user details, but this is a simplified example
    from models.usuario import Usuario
    user = Usuario.query.get(current_user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'Usuario no encontrado'}), 404
        
    return jsonify({
        'success': True,
        'data': user.to_dict()
    }), 200
