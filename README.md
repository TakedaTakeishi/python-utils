# python-utils

Módulos reutilizables de Python, unificados en su versión definitiva.
Diseñados para ser agnósticos y autocontenidos, como una librería más.

## Archivos

### Utilidades generales

| Archivo | Descripción |
|---------|-------------|
| `funciones_estandar.py` | **Módulo principal.** `input_validado`, `describe_el_error` (árbol ANSI), `cronometro`, `try_except`, `eleccion`, selectores de archivo/carpeta/imagen/documento/csv con tkinter, `validar_ruta_sistema`, `obtener_info_sistema`, configuración automática de DPI |
| `utilidades.py` | Versión ligera: `cronometro`, `try_except`, `escribe_el_error`, `input_validado`, `cargar_enlace_imagen`, `eleccion` |
| `menu.py` | Sistema de menús OOP con `Opcion`, `Menu` y `OpcionSubmenu`. Depende de `funciones_estandar` |

### Procesamiento de imágenes

| Archivo | Descripción |
|---------|-------------|
| `funciones_PDI.py` | Procesamiento de imágenes con OpenCV: `input_validado`, `menu`, `es_gris`, `histograma`, `imprimir_matriz` |
| `imagen.py` | Clase `Imagen` completa con `PuntoImagen`, NDArray, espacios de color, soporte para hilos |
| `color.py` | Manejo de espacios de color |

### Algoritmos

| Archivo | Descripción |
|---------|-------------|
| `algoritmo_cadena.py` | Algoritmo de la cadena |
| `algoritmo_kmeans.py` | K-means optimizado |
| `cluster.py` | Clustering con centroides de color, cálculo de distancias |
| `matriz_distancia.py` | Cálculo de matrices de distancia |

### Geometría / Puntos

| Archivo | Descripción |
|---------|-------------|
| `punto.py` | Clase `Punto` + `PuntoImagen` con numpy |
| `plano.py` | Plano con `crear_cluster`, `clasificador`, `visualizador` |
| `espacio_base.py` | Espacio con `Cluster` y `Clasificador` |

### Máquinas Turing

| Archivo | Descripción |
|---------|-------------|
| `maquina_turing.py` | Máquina de Turing con `imprimir_movimientos` |
| `cargador_maquinas.py` | Cargador de máquinas Turing |

### NLP / Datos

| Archivo | Descripción |
|---------|-------------|
| `stopwords.py` | Lista de stopwords en español (conjunto, O(1)) |
| `preprocesamiento.py` | Preprocesamiento de texto con pandas |
| `almacen_datos.py` | Almacenamiento y filtrado de datos |

### Perceptrón / Redes

| Archivo | Descripción |
|---------|-------------|
| `perceptron.py` | Implementación de perceptrón |
| `helper_RNAP.py` | Helper para redes neuronales |

### Visualización

| Archivo | Descripción |
|---------|-------------|
| `visualizadores.py` | Visualizadores genéricos |
| `visualizador_kmeans.py` | Visualizador específico para K-means |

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

- Ningún módulo depende de otro externo (excepto stdlib)
- `funciones_estandar.py` requiere `tkinter` (incluido en Python) y opcionalmente `pathvalidate`
- `funciones_PDI.py` / `imagen.py` requieren `opencv-python`, `numpy`, `matplotlib`
- `preprocesamiento.py` requiere `pandas`
- Varios módulos requieren `numpy`
