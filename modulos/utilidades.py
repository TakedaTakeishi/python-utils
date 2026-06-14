import traceback
from pathlib import Path
from functools import wraps
from typing import Any, Callable, Dict, Optional, Tuple, Union, List
import time
import tkinter as tk
from tkinter import filedialog

def cronometro(func):
    """
    Decorador para medir el tiempo de ejecución de una función.
    
    Args:
        func: Función a medir
        
    Returns:
        Función decorada
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fin = time.perf_counter()
        print(f'{func.__name__} tomó {fin - inicio:0.6f segundos} segundos')
        return resultado
    return wrapper

def try_except(func):
    """
    Decorador para manejar excepciones en funciones.
    
    Args:
        func: Función a decorar
        
    Returns:
        Función decorada
    """
    @wraps(func)
    def wrapper(*arg, **args):
        try:
            return func(*arg, **args)
        except Exception as e:
            escribe_el_error(e)
            return None
    return wrapper

def escribe_el_error(e):
    """
    Imprime información detallada sobre un error.
    
    Args:
        e: Excepción a describir
    """
    # Obtiene información detallada de la excepción
    tb = traceback.format_exc() # Información completa del error
    print("Se ha producido un error:")
    print(tb) # Muestra la traza completa del error

    # Extrae la última línea de la traza para identificar la línea exacta
    linea_error = traceback.extract_tb(e.__traceback__)[-1]
    print(f"El error ocurrió en la línea {linea_error.lineno}.")

def input_validado(texto: str, tipo: str, limites: tuple = None) -> Union[Tuple[bool, Union[int, float]], str, int, float]:
    """
    Valida la entrada del usuario según diferentes criterios.
    
    Args:
        texto (str): Mensaje que se mostrará al usuario
        tipo (str): Tipo de validación a realizar
            'entero': Número entero
            'decimal': Número decimal
            'rango_entero': Número entero dentro de un rango
            'texto': Texto no vacío
            'nombre': Nombre (alfanumérico comenzando con letra)
            'rango_decimal': Número decimal dentro de un rango
        limites (tuple, optional): Tupla con (valor_minimo, valor_maximo) para rangos
    
    Returns:
        Union[tuple, str, int, float]: Valor validado según el tipo de entrada requerida
        Para rangos retorna una tupla (bool, number) donde bool indica si está en rango
    """
    TIPOS_VALIDOS = {
        'entero',
        'decimal', 
        'rango_entero',
        'texto',
        'nombre',
        'rango_decimal'
    }
    
    if tipo not in TIPOS_VALIDOS:
        raise ValueError(f"Tipo de validación no válido. Tipos válidos: {TIPOS_VALIDOS}")
    
    if 'rango' in tipo and limites is None:
        raise ValueError("Se requieren límites para validar rangos")

    MENSAJES_ERROR = {
        'numero': "Error: Debe ingresar un número válido",
        'rango': f"Error: El valor debe estar entre {limites[0]} y {limites[1]}" if limites else "",
        'vacio': "Error: El campo no puede estar vacío",
        'primer_caracter': "Error: El primer caracter debe ser una letra",
        'alfanumerico': "Error: Solo se permiten caracteres alfanuméricos y espacios"
    }

    while True:
        try:
            match tipo:
                case 'entero':
                    valor = int(input(texto))
                    return valor
                    
                case 'decimal':
                    valor = float(input(texto))
                    return valor
                    
                case 'rango_entero' | 'rango_decimal':
                    tipo_num = 'entero' if tipo == 'rango_entero' else 'decimal'
                    valor = input_validado(f"{texto} ({limites[0]}, {limites[1]}): ", 
                                        tipo_num)
                    
                    if limites[0] <= valor <= limites[1]:
                        return True, valor
                    print(MENSAJES_ERROR['rango'])
                    return False, valor
                    
                case 'texto':
                    valor = input(texto).strip()
                    if valor:
                        return valor
                    print(MENSAJES_ERROR['vacio'])
                    
                case 'nombre':
                    valor = input_validado(texto, 'texto')
                    
                    if not valor[0].isalpha():
                        print(MENSAJES_ERROR['primer_caracter'])
                        continue
                        
                    if not all(c.isalnum() or c.isspace() for c in valor):
                        print(MENSAJES_ERROR['alfanumerico'])
                        continue
                        
                    return valor
                    
        except ValueError:
            print(MENSAJES_ERROR['numero'])

def cargar_enlace_imagen() -> Optional[Path]:
    """ 
    Función para cargar una imagen desde el sistema de archivos.
    
    Returns:
        Path opcional con la ruta del archivo seleccionado
    """
    try:
        # Verificar si ya hay una instancia de Tk
        root = tk.Tk() if not hasattr(tk, '_default_root') or not tk._default_root else tk.Toplevel()
        root.withdraw()  # Ocultar la ventana principal
        
        # Configurar ventana de diálogo
        ruta = filedialog.askopenfilename(
            title="Seleccionar imagen",
            filetypes=[
                ("Archivos de imagen", "*.png *.jpg *.jpeg *.bmp *.tiff *.gif"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        # Destruir la ventana solo si no es la raíz por defecto
        if not hasattr(tk, '_default_root') or root is not tk._default_root:
            root.destroy()
        
        return Path(ruta) if ruta else None
    
    except Exception as e:
        print(f"Error al cargar la imagen: {e}")
        return None

def eleccion(pregunta: str) -> bool:
    """ 
    Función para preguntar al usuario si desea continuar con una acción.
    
    Args:
        pregunta: Texto de la pregunta
        
    Returns:
        True si la respuesta es afirmativa, False en caso contrario
    """
    while True:
        choice = input(f"\n{pregunta} (s/n): ")
        if choice.upper() in ['S', 'SI']:
            return True
        elif choice.upper() in ['N', 'NO']:
            return False
        print('>>> Opción inválida, intenta otra vez.')