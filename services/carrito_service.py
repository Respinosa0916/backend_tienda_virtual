from database.connection import db
from models.carrito import Carrito, CarritoDetalle
from models.videojuego import Videojuego

class CarritoService:
    @staticmethod
    def get_carrito(id_usuario):
        carrito = Carrito.query.filter_by(id_usuario=id_usuario).first()
        if not carrito:
            # Create one if it doesn't exist
            carrito = Carrito(id_usuario=id_usuario)
            db.session.add(carrito)
            db.session.commit()
            
        return carrito.to_dict()
        
    @staticmethod
    def add_item(id_usuario, id_juego, cantidad=1):
        carrito = Carrito.query.filter_by(id_usuario=id_usuario).first()
        if not carrito:
            carrito = Carrito(id_usuario=id_usuario)
            db.session.add(carrito)
            db.session.flush() # Get ID without committing
            
        juego = Videojuego.query.get(id_juego)
        if not juego:
            return {'success': False, 'message': 'Juego no encontrado'}
            
        if juego.stock < cantidad:
            return {'success': False, 'message': 'Stock insuficiente'}
            
        # Check if item already in cart
        detalle = CarritoDetalle.query.filter_by(id_carrito=carrito.id_carrito, id_juego=id_juego).first()
        
        try:
            if detalle:
                detalle.cantidad += cantidad
            else:
                detalle = CarritoDetalle(
                    id_carrito=carrito.id_carrito,
                    id_juego=id_juego,
                    cantidad=cantidad,
                    precio=juego.precio
                )
                db.session.add(detalle)
                
            db.session.commit()
            return {'success': True, 'data': carrito.to_dict()}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}

    @staticmethod
    def remove_item(id_usuario, id_juego):
        carrito = Carrito.query.filter_by(id_usuario=id_usuario).first()
        if not carrito:
            return {'success': False, 'message': 'Carrito no encontrado'}
            
        detalle = CarritoDetalle.query.filter_by(id_carrito=carrito.id_carrito, id_juego=id_juego).first()
        if not detalle:
            return {'success': False, 'message': 'Juego no está en el carrito'}
            
        try:
            db.session.delete(detalle)
            db.session.commit()
            return {'success': True, 'message': 'Item removido', 'data': carrito.to_dict()}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
            
    @staticmethod
    def clear_carrito(id_usuario):
        carrito = Carrito.query.filter_by(id_usuario=id_usuario).first()
        if not carrito:
            return {'success': True, 'message': 'Carrito ya está vacío'}
            
        try:
            CarritoDetalle.query.filter_by(id_carrito=carrito.id_carrito).delete()
            db.session.commit()
            return {'success': True, 'message': 'Carrito vaciado exitosamente'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
