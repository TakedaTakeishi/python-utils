"""
python-utils - Colección de módulos Python reutilizables
"""

# Utilidades principales
from .funciones_estandar import (
    input_validado,
    eleccion,
    describe_el_error,
    cronometro,
    try_except,
    seleccionar_archivo,
    seleccionar_carpeta,
    seleccionar_imagen,
    seleccionar_documento,
    seleccionar_csv,
    cargar_enlace_imagen,
    validar_ruta_sistema,
    obtener_info_sistema,
)

# Menús
from .menu import Menu, Opcion, OpcionSubmenu

# Utilidades adicionales
from .utilidades import (
    cronometro as cronometro_simple,
    try_except as try_except_simple,
    escribe_el_error,
)

__version__ = "0.1.0"
__author__ = "TakedaTakeishi"

__all__ = [
    # Funciones principales
    "input_validado",
    "eleccion",
    "describe_el_error",
    "cronometro",
    "try_except",
    # Selectores de archivo
    "seleccionar_archivo",
    "seleccionar_carpeta",
    "seleccionar_imagen",
    "seleccionar_documento",
    "seleccionar_csv",
    "cargar_enlace_imagen",
    # Utilidades del sistema
    "validar_ruta_sistema",
    "obtener_info_sistema",
    # Menús
    "Menu",
    "Opcion",
    "OpcionSubmenu",
    # Utilidades simples
    "escribe_el_error",
]
