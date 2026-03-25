from database.connection import db
from datetime import datetime

class Resena(db.Model):
    __tablename__ = 'resenas'

    id_resena = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario', ondelete='CASCADE'), nullable=False)
    id_juego = db.Column(db.Integer, db.ForeignKey('videojuegos.id_juego', ondelete='CASCADE'), nullable=False)
    calificacion = db.Column(db.Integer, nullable=False) # Should be between 1 and 5
    comentario = db.Column(db.Text, nullable=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id_resena': self.id_resena,
            'id_usuario': self.id_usuario,
            'id_juego': self.id_juego,
            'calificacion': self.calificacion,
            'comentario': self.comentario,
            'fecha': self.fecha.strftime('%Y-%m-%d %H:%M:%S')
        }
