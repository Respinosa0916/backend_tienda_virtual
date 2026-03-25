from database.connection import db
from models.pedido import Pedido, PedidoDetalle
from models.carrito import Carrito, CarritoDetalle
from models.pago import Pago
from models.videojuego import Videojuego

class PedidoService:
    @staticmethod
    def create_from_carrito(id_usuario, metodo_pago="Tarjeta"):
        carrito = Carrito.query.filter_by(id_usuario=id_usuario).first()
        
        if not carrito or not carrito.detalles:
            return {'success': False, 'message': 'El carrito está vacío'}, 400
            
        try:
            # Create new order
            nuevo_pedido = Pedido(id_usuario=id_usuario)
            db.session.add(nuevo_pedido)
            db.session.flush() # To get the new ID
            
            total_monto = 0
            
            # Transfer items and calculate total
            for detalle in carrito.detalles:
                # Check stock before processing
                juego = Videojuego.query.get(detalle.id_juego)
                if not juego or juego.stock < detalle.cantidad:
                    db.session.rollback()
                    return {'success': False, 'message': f'Stock insuficiente para: {juego.titulo if juego else "Juego desconocido"}'}, 400
                    
                # Deduct stock
                juego.stock -= detalle.cantidad
                
                # Add order detail
                pedido_detalle = PedidoDetalle(
                    id_pedido=nuevo_pedido.id_pedido,
                    id_juego=detalle.id_juego,
                    cantidad=detalle.cantidad,
                    precio_unitario=detalle.precio
                )
                db.session.add(pedido_detalle)
                
                total_monto += (detalle.precio * detalle.cantidad)
                
            # Create Payment record
            nuevo_pago = Pago(
                id_pedido=nuevo_pedido.id_pedido,
                monto=total_monto,
                metodo_pago=metodo_pago,
                estado='completado' # Simplified for this example
            )
            db.session.add(nuevo_pago)
            
            # Clear user cart
            CarritoDetalle.query.filter_by(id_carrito=carrito.id_carrito).delete()
            
            db.session.commit()
            
            # Refresh from DB to load relationships for dict
            pedido_final = Pedido.query.get(nuevo_pedido.id_pedido)
            
            return {
                'success': True, 
                'message': 'Pedido creado exitosamente',
                'data': {
                    'pedido': pedido_final.to_dict(),
                    'total': float(total_monto)
                }
            }, 201
            
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}, 500

    @staticmethod
    def get_user_pedidos(id_usuario):
        pedidos = Pedido.query.filter_by(id_usuario=id_usuario).order_by(Pedido.fecha_pedido.desc()).all()
        return [p.to_dict() for p in pedidos]

    @staticmethod
    def get_by_id(id_pedido):
        pedido = Pedido.query.get(id_pedido)
        if not pedido:
            return None
        return pedido.to_dict()
