import pytest
from patron import obtener_usuarios

def test_obtener_usuarios_tiene_claves_necesarias():
    """Verifica que obtener_usuarios() devuelva diccionarios con las claves 'id' y 'nombre_completo'."""
    usuarios = obtener_usuarios()
    assert len(usuarios) > 0, "obtener_usuarios() debería devolver al menos un usuario"
    for usuario in usuarios:
        assert "id" in usuario, f"Cada usuario debería tener la clave 'id', got {usuario}"
        assert "nombre_completo" in usuario, f"Cada usuario debería tener la clave 'nombre_completo', got {usuario}"