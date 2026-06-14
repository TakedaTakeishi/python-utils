# python-utils

Colección de módulos Python reutilizables, unificados en su versión definitiva. Diseñados para ser agnósticos y autocontenidos, como una librería más.

## Instalación rápida

```bash
# Instalación básica
pip install git+https://github.com/TakedaTakeishi/python-utils.git

# Con soporte de imágenes (OpenCV, numpy, matplotlib)
pip install "python-utils[imagenes] @ git+https://github.com/TakedaTakeishi/python-utils.git"

# Con todas las dependencias
pip install "python-utils[all] @ git+https://github.com/TakedaTakeishi/python-utils.git"

# Modo desarrollo (cambios instantáneos)
git clone https://github.com/TakedaTakeishi/python-utils.git
cd python-utils
pip install -e .
```

Para una guía completa de instalación, ver [GUIA_INSTALACION.md](GUIA_INSTALACION.md).

## Uso rápido

```python
from python_utils import input_validado, eleccion, Menu, Opcion

# Validar entrada
edad = input_validado("Ingresa tu edad", tipo="entero")

# Pregunta sí/no
continuar = eleccion("¿Deseas continuar?")

# Crear menú
class MiOpcion(Opcion):
    def ejecutar(self):
        print("¡Hola mundo!")

menu = Menu([MiOpcion("Saludar")], titulo="Mi Menú")
menu.iniciar()
```

## Módulos disponibles

### Utilidades generales

| Módulo | Descripción |
|--------|-------------|
| `funciones_estandar` | **Módulo principal.** `input_validado`, `describe_el_error` (árbol ANSI), `cronometro`, `try_except`, `eleccion`, selectores de archivo/carpeta/imagen/documento/csv con tkinter, `validar_ruta_sistema`, `obtener_info_sistema`, configuración automática de DPI |
| `utilidades` | Versión ligera: `cronometro`, `try_except`, `escribe_el_error`, `input_validado`, `cargar_enlace_imagen`, `eleccion` |
| `menu` | Sistema de menús OOP con `Opcion`, `Menu` y `OpcionSubmenu`. Depende de `funciones_estandar` |

### Procesamiento de imágenes

| Módulo | Descripción |
|--------|-------------|
| `funciones_PDI` | Procesamiento de imágenes con OpenCV: `input_validado`, `menu`, `es_gris`, `histograma`, `imprimir_matriz` |
| `imagen` | Clase `Imagen` completa con `PuntoImagen`, NDArray, espacios de color, soporte para hilos |
| `color` | Manejo de espacios de color |

### Algoritmos

| Módulo | Descripción |
|--------|-------------|
| `algoritmo_cadena` | Algoritmo de la cadena |
| `algoritmo_kmeans` | K-means optimizado |
| `cluster` | Clustering con centroides de color, cálculo de distancias |
| `matriz_distancia` | Cálculo de matrices de distancia |

### Geometría / Puntos

| Módulo | Descripción |
|--------|-------------|
| `punto` | Clase `Punto` + `PuntoImagen` con numpy |
| `plano` | Plano con `crear_cluster`, `clasificador`, `visualizador` |
| `espacio_base` | Espacio con `Cluster` y `Clasificador` |

### Máquinas Turing

| Módulo | Descripción |
|--------|-------------|
| `maquina_turing` | Máquina de Turing con `imprimir_movimientos` |
| `cargador_maquinas` | Cargador de máquinas Turing |

### NLP / Datos

| Módulo | Descripción |
|--------|-------------|
| `stopwords` | Lista de stopwords en español (conjunto, O(1)) |
| `preprocesamiento` | Preprocesamiento de texto con pandas |
| `almacen_datos` | Almacenamiento y filtrado de datos |

### Perceptrón / Redes

| Módulo | Descripción |
|--------|-------------|
| `perceptron` | Implementación de perceptrón |
| `helper_RNAP` | Helper para redes neuronales |

### Visualización

| Módulo | Descripción |
|--------|-------------|
| `visualizadores` | Visualizadores genéricos |
| `visualizador_kmeans` | Visualizador específico para K-means |

## Historial de cambios de `funciones_estandar`

Ver el docstring al inicio de `funciones_estandar.py` para el historial completo:
V1 → V2 → V2.1 → V2.2 → **V2.3 (definitiva)**

## Mejoras pendientes

### `funciones_estandar.py`

- **Refactor SOLID**: Separar `input_validado` en validadores individuales (principio OCP) para poder agregar nuevos tipos sin modificar el código existente.
- **`escribe_el_error` como decorador/etiqueta**: Convertir `escribe_el_error` en una etiqueta reutilizable en lugar de una función que se llama manualmente.
- **Tests unitarios**: Agregar tests para `input_validado`, `eleccion`, `describe_el_error` y los selectores de archivo.
- **Manejo de dependencias opcionales**: Hacer que `pathvalidate`, `numpy`, etc. sean importaciones diferidas (lazy imports) para no romper si no están instalados.
- **Tipado completo**: Agregar `TypedDict` para los retornos de `obtener_info_sistema` y mejorar las anotaciones de tipo en general.

### `menu.py`

- **Separar la lógica de input**: Extraer la validación de entrada del menú para que no dependa del comportamiento específico de `input_validado` de `funciones_estandar`.
- **Eventos de teclado**: Soporte para navegación por teclado (flechas, enter) además de entrada numérica.

### Generales

- **Consistencia de imports**: Unificar el estilo de imports entre módulos (unos usan `from x import y`, otros `import x`).
- **Documentación con ejemplos**: Agregar ejemplos de uso en cada módulo (doctests o ejemplos en el docstring).

## Dependencias

- **Base**: Solo requiere Python 3.10+ y `tkinter` (incluido en Python estándar)
- **Opcional**: `pathvalidate` (para `validar_ruta_sistema`)
- **Imágenes**: `opencv-python`, `numpy`, `matplotlib`
- **NLP**: `pandas`, `numpy`

Ver [pyproject.toml](pyproject.toml) para la lista completa de dependencias opcionales.

## Licencia

MIT License - ver archivo [LICENSE](LICENSE) para detalles completos.
