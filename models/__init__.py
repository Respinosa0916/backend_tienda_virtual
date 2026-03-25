# Import all models to ensure they are registered with SQLAlchemy
from models.usuario import Usuario
from models.categoria import Categoria
from models.plataforma import Plataforma, videojuegos_plataformas
from models.videojuego import Videojuego, Oferta
from models.pedido import Pedido, PedidoDetalle
from models.carrito import Carrito, CarritoDetalle
from models.pago import Pago
from models.resena import Resena

__all__ = [
    'Usuario',
    'Categoria',
    'Plataforma',
    'videojuegos_plataformas',
    'Videojuego',
    'Oferta',
    'Pedido',
    'PedidoDetalle',
    'Carrito',
    'CarritoDetalle',
    'Pago',
    'Resena'
]
