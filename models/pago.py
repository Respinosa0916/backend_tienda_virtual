from database.connection import db
from datetime import datetime

class Pago(db.Model):
    __tablename__ = 'pagos'

    id_pago = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_pedido = db.Column(db.Integer, db.ForeignKey('pedidos.id_pedido'), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)
    metodo_pago = db.Column(db.String(100), nullable=True)
    fecha_pago = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    estado = db.Column(db.Enum('pendiente', 'completado', 'fallido', 'reembolsado'), nullable=False, default='pendiente')

    def to_dict(self):
        return {
            'id_pago': self.id_pago,
            'id_pedido': self.id_pedido,
            'monto': float(self.monto),
            'metodo_pago': self.metodo_pago,
            'fecha_pago': self.fecha_pago.strftime('%Y-%m-%d %H:%M:%S'),
            'estado': self.estado
        }
