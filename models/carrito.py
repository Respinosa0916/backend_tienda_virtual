from database.connection import db
from datetime import datetime

class Carrito(db.Model):
    __tablename__ = 'carritos'

    id_carrito = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario', ondelete='CASCADE'), nullable=False)
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    detalles = db.relationship('CarritoDetalle', backref='carrito', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id_carrito': self.id_carrito,
            'id_usuario': self.id_usuario,
            'fecha_creacion': self.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S'),
            'detalles': [d.to_dict() for d in self.detalles]
        }

class CarritoDetalle(db.Model):
    __tablename__ = 'carrito_detalle'

    id_detalle = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_carrito = db.Column(db.Integer, db.ForeignKey('carritos.id_carrito', ondelete='CASCADE'), nullable=False)
    id_juego = db.Column(db.Integer, db.ForeignKey('videojuegos.id_juego'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False, default=1)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Helper to get the actual game information in nested dictionaries
    videojuego = db.relationship('Videojuego', lazy=True)

    def to_dict(self):
        return {
            'id_detalle': self.id_detalle,
            'id_carrito': self.id_carrito,
            'id_juego': self.id_juego,
            'cantidad': self.cantidad,
            'precio': float(self.precio),
            'videojuego': self.videojuego.to_dict() if self.videojuego else None
        }
