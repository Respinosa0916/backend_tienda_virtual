from database.connection import db
from datetime import datetime
from models.plataforma import videojuegos_plataformas # Import associations

class Videojuego(db.Model):
    __tablename__ = 'videojuegos'

    id_juego = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(255), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    imagen = db.Column(db.String(500), nullable=True)
    id_categoria = db.Column(db.Integer, db.ForeignKey('categorias.id_categoria'), nullable=True)
    id_vendedor = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'), nullable=True)
    fecha_publicacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    plataformas = db.relationship('Plataforma', secondary=videojuegos_plataformas, backref=db.backref('videojuegos', lazy=True))
    ofertas = db.relationship('Oferta', backref='videojuego', lazy=True, cascade="all, delete-orphan")
    resenas = db.relationship('Resena', backref='videojuego', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id_juego': self.id_juego,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'precio': float(self.precio),
            'stock': self.stock,
            'imagen': self.imagen,
            'id_categoria': self.id_categoria,
            'id_vendedor': self.id_vendedor,
            'fecha_publicacion': self.fecha_publicacion.strftime('%Y-%m-%d %H:%M:%S'),
            'plataformas': [p.to_dict() for p in self.plataformas]
        }

class Oferta(db.Model):
    __tablename__ = 'ofertas'

    id_oferta = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_juego = db.Column(db.Integer, db.ForeignKey('videojuegos.id_juego', ondelete='CASCADE'), nullable=False)
    porcentaje_descuento = db.Column(db.Numeric(5, 2), nullable=False)
    fecha_inicio = db.Column(db.Date, nullable=False)
    fecha_fin = db.Column(db.Date, nullable=False)

    def to_dict(self):
        return {
            'id_oferta': self.id_oferta,
            'id_juego': self.id_juego,
            'porcentaje_descuento': float(self.porcentaje_descuento),
            'fecha_inicio': self.fecha_inicio.strftime('%Y-%m-%d'),
            'fecha_fin': self.fecha_fin.strftime('%Y-%m-%d')
        }
