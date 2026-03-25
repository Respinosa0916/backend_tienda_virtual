from database.connection import db
from datetime import datetime

class Categoria(db.Model):
    __tablename__ = 'categorias'

    id_categoria = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)

    # Relationships
    videojuegos = db.relationship('Videojuego', backref='categoria', lazy=True)

    def to_dict(self):
        return {
            'id_categoria': self.id_categoria,
            'nombre': self.nombre
        }
