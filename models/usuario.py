from database.connection import db
from datetime import datetime

class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id_usuario = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    contrasena = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.Enum('cliente', 'vendedor', 'admin'), nullable=False, default='cliente')
    fecha_registro = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    estado = db.Column(db.Enum('activo', 'inactivo', 'suspendido'), nullable=False, default='activo')

    # Relationships
    videojuegos = db.relationship('Videojuego', backref='vendedor', lazy=True)
    pedidos = db.relationship('Pedido', backref='usuario', lazy=True)
    carritos = db.relationship('Carrito', backref='usuario', lazy=True)
    resenas = db.relationship('Resena', backref='usuario', lazy=True)

    def to_dict(self):
        return {
            'id_usuario': self.id_usuario,
            'nombre': self.nombre,
            'email': self.email,
            'rol': self.rol,
            'fecha_registro': self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S'),
            'estado': self.estado
        }
