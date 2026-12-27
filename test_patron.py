import pytest
from patron import obtener_usuarios

def test_obtener_usuarios_devuelve_id_y_nombre_completo():
    usuarios = obtener_usuarios()
    for usuario in usuarios:
        assert "id" in usuario, f"Falta la clave 'id' en {usuario}"
        assert "nombre_completo" in usuario, f"Falta la clave 'nombre_completo' en {usuario}"
