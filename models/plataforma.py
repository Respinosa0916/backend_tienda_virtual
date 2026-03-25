from database.connection import db

class Plataforma(db.Model):
    __tablename__ = 'plataformas'

    id_plataforma = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            'id_plataforma': self.id_plataforma,
            'nombre': self.nombre
        }

# Association Table for Many-to-Many Relationship (Videojuegos <-> Plataformas)
videojuegos_plataformas = db.Table('videojuegos_plataformas',
    db.Column('id_juego', db.Integer, db.ForeignKey('videojuegos.id_juego'), primary_key=True),
    db.Column('id_plataforma', db.Integer, db.ForeignKey('plataformas.id_plataforma'), primary_key=True)
)
