from database.connection import db
from datetime import datetime

class Pedido(db.Model):
    __tablename__ = 'pedidos'

    id_pedido = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'), nullable=False)
    fecha_pedido = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    detalles = db.relationship('PedidoDetalle', backref='pedido', lazy=True, cascade="all, delete-orphan")
    pagos = db.relationship('Pago', backref='pedido', lazy=True)

    def to_dict(self):
        return {
            'id_pedido': self.id_pedido,
            'id_usuario': self.id_usuario,
            'fecha_pedido': self.fecha_pedido.strftime('%Y-%m-%d %H:%M:%S'),
            'detalles': [d.to_dict() for d in self.detalles]
        }

class PedidoDetalle(db.Model):
    __tablename__ = 'pedido_detalle'

    id_detalle = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_pedido = db.Column(db.Integer, db.ForeignKey('pedidos.id_pedido', ondelete='CASCADE'), nullable=False)
    id_juego = db.Column(db.Integer, db.ForeignKey('videojuegos.id_juego'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False, default=1)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Optional direct relationship to get game info
    videojuego = db.relationship('Videojuego', lazy=True)

    def to_dict(self):
        return {
            'id_detalle': self.id_detalle,
            'id_pedido': self.id_pedido,
            'id_juego': self.id_juego,
            'cantidad': self.cantidad,
            'precio_unitario': float(self.precio_unitario),
            'videojuego': self.videojuego.titulo if self.videojuego else None
        }
