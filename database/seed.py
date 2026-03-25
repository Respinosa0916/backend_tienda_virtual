from database.connection import db
from models.usuario import Usuario
from werkzeug.security import generate_password_hash

def seed_usuarios():
    """
    Inserta usuarios de prueba para los 3 roles si no existen todavía.
    Se ejecuta automáticamente al iniciar la aplicación.
    """
    usuarios_semilla = [
        {
            'nombre': 'Administrador',
            'email': 'admin@tienda.com',
            'contrasena': 'admin123',
            'rol': 'admin'
        },
        {
            'nombre': 'Vendedor Demo',
            'email': 'vendedor@tienda.com',
            'contrasena': 'vendedor123',
            'rol': 'vendedor'
        },
        {
            'nombre': 'Cliente Demo',
            'email': 'cliente@tienda.com',
            'contrasena': 'cliente123',
            'rol': 'cliente'
        }
    ]

    creados = 0
    for u in usuarios_semilla:
        existe = Usuario.query.filter_by(email=u['email']).first()
        if not existe:
            nuevo = Usuario(
                nombre=u['nombre'],
                email=u['email'],
                contrasena=u['contrasena'],  # Guardamos en texto plano para compatibilidad con el login dual
                rol=u['rol'],
                estado='activo'
            )
            db.session.add(nuevo)
            creados += 1

    if creados > 0:
        db.session.commit()
        print(f"[SEED] Se crearon {creados} usuario(s) de prueba:")
        print("  - admin@tienda.com / admin123  (admin)")
        print("  - vendedor@tienda.com / vendedor123  (vendedor)")
        print("  - cliente@tienda.com / cliente123  (cliente)")
    else:
        print("[SEED] Usuarios de prueba ya existen, no se crearon nuevos.")


def run_seeds():
    """Ejecuta todos los seeders del proyecto."""
    seed_usuarios()
