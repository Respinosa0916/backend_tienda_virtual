from database.connection import db
from models.videojuego import Videojuego
from models.categoria import Categoria
from models.plataforma import Plataforma

class VideojuegoService:
    @staticmethod
    def get_all(categoria_id=None, plataforma_id=None):
        query = Videojuego.query
        
        if categoria_id:
            query = query.filter_by(id_categoria=categoria_id)
            
        if plataforma_id:
            query = query.filter(Videojuego.plataformas.any(id_plataforma=plataforma_id))
            
        juegos = query.all()
        return [j.to_dict() for j in juegos]

    @staticmethod
    def get_by_id(id_juego):
        juego = Videojuego.query.get(id_juego)
        if not juego:
            return None
        return juego.to_dict()

    @staticmethod
    def create(data):
        try:
            nuevo_juego = Videojuego(
                titulo=data.get('titulo'),
                descripcion=data.get('descripcion'),
                precio=data.get('precio'),
                stock=data.get('stock', 0),
                imagen=data.get('imagen'),
                id_categoria=data.get('id_categoria'),
                id_vendedor=data.get('id_vendedor')
            )
            
            # Handle platforms if provided
            plataformas_ids = data.get('plataformas', [])
            if plataformas_ids:
                plataformas = Plataforma.query.filter(Plataforma.id_plataforma.in_(plataformas_ids)).all()
                nuevo_juego.plataformas = plataformas
                
            db.session.add(nuevo_juego)
            db.session.commit()
            return {'success': True, 'data': nuevo_juego.to_dict()}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}

    @staticmethod
    def update(id_juego, data):
        juego = Videojuego.query.get(id_juego)
        if not juego:
            return {'success': False, 'message': 'Juego no encontrado'}
            
        try:
            if 'titulo' in data: juego.titulo = data['titulo']
            if 'descripcion' in data: juego.descripcion = data['descripcion']
            if 'precio' in data: juego.precio = data['precio']
            if 'stock' in data: juego.stock = data['stock']
            if 'imagen' in data: juego.imagen = data['imagen']
            if 'id_categoria' in data: juego.id_categoria = data['id_categoria']
            
            # Update platforms if provided
            if 'plataformas' in data:
                plataformas = Plataforma.query.filter(Plataforma.id_plataforma.in_(data['plataformas'])).all()
                juego.plataformas = plataformas
                
            db.session.commit()
            return {'success': True, 'data': juego.to_dict()}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}

    @staticmethod
    def delete(id_juego):
        juego = Videojuego.query.get(id_juego)
        if not juego:
            return {'success': False, 'message': 'Juego no encontrado'}
            
        try:
            db.session.delete(juego)
            db.session.commit()
            return {'success': True, 'message': 'Juego eliminado'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}
