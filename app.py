from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

# Import Configuration
from config import Config

# Import Database connection
from database.connection import db
from database.seed import run_seeds

# Import Blueprints
from routes import auth_bp, videojuego_bp, carrito_bp, pedido_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)

    # Ensure tables exist and load seed data on every startup
    with app.app_context():
        # Import models to register them with SQLAlchemy before db.create_all()
        from models.usuario import Usuario  # noqa: F401
        from models.categoria import Categoria  # noqa: F401
        from models.plataforma import Plataforma  # noqa: F401
        from models.videojuego import Videojuego, Oferta  # noqa: F401
        from models.carrito import Carrito, CarritoDetalle  # noqa: F401
        from models.pedido import Pedido, PedidoDetalle  # noqa: F401
        from models.pago import Pago  # noqa: F401
        from models.resena import Resena  # noqa: F401
        db.create_all()
        run_seeds()
    CORS(app) # Enable CORS for Vue.js frontend to access
    jwt = JWTManager(app)

    # Custom JWT error handlers (optional but good for JSON APIs)
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({
            'success': False,
            'message': 'Token de autorización requerido'
        }), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({
            'success': False,
            'message': 'Token inválido'
        }), 401

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({
            'success': False,
            'message': 'El token ha expirado. Por favor inicie sesión nuevamente.'
        }), 401
        
    # Register blueprints (routes)
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(videojuego_bp, url_prefix='/api/videojuegos')
    app.register_blueprint(carrito_bp, url_prefix='/api/carrito')
    app.register_blueprint(pedido_bp, url_prefix='/api/pedidos')
    
    # Simple Health Check route
    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'API funcionando correctamente'}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)
