# Expose services for easier importing
from services.auth_service import AuthService
from services.videojuego_service import VideojuegoService
from services.carrito_service import CarritoService
from services.pedido_service import PedidoService

__all__ = [
    'AuthService',
    'VideojuegoService',
    'CarritoService',
    'PedidoService'
]
