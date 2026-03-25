# Expose routes
from routes.auth_routes import auth_bp
from routes.videojuego_routes import videojuego_bp
from routes.carrito_routes import carrito_bp
from routes.pedido_routes import pedido_bp

__all__ = [
    'auth_bp',
    'videojuego_bp',
    'carrito_bp',
    'pedido_bp'
]
