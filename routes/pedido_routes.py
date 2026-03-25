from flask import Blueprint, request, jsonify
from services.pedido_service import PedidoService
from flask_jwt_extended import jwt_required, get_jwt_identity

pedido_bp = Blueprint('pedidos', __name__)

@pedido_bp.route('/checkout', methods=['POST'])
@jwt_required()
def create_pedido_from_carrito():
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    metodo_pago = data.get('metodo_pago', 'Tarjeta')
    
    result, status_code = PedidoService.create_from_carrito(user_id, metodo_pago)
    return jsonify(result), status_code

@pedido_bp.route('/mis-pedidos', methods=['GET'])
@jwt_required()
def get_mis_pedidos():
    user_id = get_jwt_identity()
    pedidos = PedidoService.get_user_pedidos(user_id)
    return jsonify({'success': True, 'data': pedidos}), 200

@pedido_bp.route('/<int:id_pedido>', methods=['GET'])
@jwt_required()
def get_pedido(id_pedido):
    user_id = int(get_jwt_identity())
    pedido = PedidoService.get_by_id(id_pedido)
    
    if not pedido:
        return jsonify({'success': False, 'message': 'Pedido no encontrado'}), 404
        
    # Security check: User can only see their own orders (unless admin, which we're simplifying here)
    if pedido.get('id_usuario') != user_id:
        return jsonify({'success': False, 'message': 'Acceso denegado'}), 403
        
    return jsonify({'success': True, 'data': pedido}), 200
