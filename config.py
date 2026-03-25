import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

class Config:
    """Base configuration class."""
    # Intenta cargar la SECRET_KEY desde una variable de entorno; de lo contrario, usa una predeterminada.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-key-for-flask-app'
    
    # Configuración de SQLAlchemy
    # Formato de URI: mysql+pymysql://nombredeusuario:contraseña@host/nombre_de_base_de_datos
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{os.environ.get('MYSQL_USER', 'root')}:"
        f"{os.environ.get('MYSQL_PASSWORD', '')}@"
        f"{os.environ.get('MYSQL_HOST', 'localhost')}/"
        f"{os.environ.get('MYSQL_DB', 'tienda_videojuegos')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT configuration
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-super-secret-key'
    # Optional: Set token expiration times (e.g., 1 day)
    from datetime import timedelta
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=1)
