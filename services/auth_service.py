import datetime
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from models.usuario import Usuario
from database.connection import db

class AuthService:
    @staticmethod
    def register_user(nombre, email, contrasena, rol='cliente'):
        # Check if user exists
        if Usuario.query.filter_by(email=email).first():
            return {'success': False, 'message': 'Email ya está registrado'}, 400
        
        # Hash password in a real app, though the DB schema provided might just have plain text
        # If it's plain text in the existing DB, this will need to be adjusted, but best practice is hash.
        hashed_pw = generate_password_hash(contrasena)
        
        nuevo_usuario = Usuario(
            nombre=nombre,
            email=email,
            contrasena=hashed_pw,
            rol=rol
        )
        
        try:
            db.session.add(nuevo_usuario)
            db.session.commit()
            return {'success': True, 'message': 'Usuario registrado exitosamente', 'data': nuevo_usuario.to_dict()}, 201
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': str(e)}, 500

    @staticmethod
    def login(email, contrasena):
        usuario = Usuario.query.filter_by(email=email).first()
        
        # Validate user and password 
        # Note: If the existing DB has plain text passwords e.g. 'admin123', check_password_hash will fail.
        # Handling both for compatibility with the SQL dump:
        if not usuario:
            return {'success': False, 'message': 'Credenciales inválidas'}, 401
            
        password_is_valid = False
        if usuario.contrasena.startswith('scrypt:') or usuario.contrasena.startswith('pbkdf2:'):
            password_is_valid = check_password_hash(usuario.contrasena, contrasena)
        else:
            # Fallback for plain text stored passwords like 'admin123'
            password_is_valid = (usuario.contrasena == contrasena)
            
        if not password_is_valid:
            return {'success': False, 'message': 'Credenciales inválidas'}, 401
            
        if usuario.estado != 'activo':
            return {'success': False, 'message': 'La cuenta no está activa'}, 403

        # Create JWT token
        access_token = create_access_token(
            identity=str(usuario.id_usuario),
            additional_claims={'rol': usuario.rol}
        )
        
        return {
            'success': True, 
            'message': 'Login exitoso', 
            'token': access_token,
            'usuario': usuario.to_dict()
        }, 200
