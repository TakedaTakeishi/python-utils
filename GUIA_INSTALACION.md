# Guía de Instalación y Uso

Esta guía te ayudará a instalar y usar `python-utils` en tus proyectos de la manera más conveniente posible.

## Tabla de Contenidos

1. [Instalación](#instalación)
2. [Uso Básico](#uso-básico)
3. [Modo Desarrollo (Editable)](#modo-desarrollo-editable)
4. [Estructura del Paquete](#estructura-del-paquete)
5. [Ejemplos de Uso](#ejemplos-de-uso)
6. [Solución de Problemas](#solución-de-problemas)

---

## Instalación

### Opción 1: Instalación desde GitHub (Recomendada para usuarios)

Si solo quieres **usar** los módulos sin modificarlos:

```bash
pip install git+https://github.com/TakedaTakeishi/python-utils.git
```

Para instalar con dependencias opcionales (imágenes, NLP):

```bash
# Con soporte de imágenes (OpenCV, numpy, matplotlib)
pip install "python-utils[imagenes] @ git+https://github.com/TakedaTakeishi/python-utils.git"

# Con soporte de NLP (pandas, numpy)
pip install "python-utils[nlp] @ git+https://github.com/TakedaTakeishi/python-utils.git"

# Con todas las dependencias
pip install "python-utils[all] @ git+https://github.com/TakedaTakeishi/python-utils.git"
```

### Opción 2: Clonar e instalar localmente

```bash
git clone https://github.com/TakedaTakeishi/python-utils.git
cd python-utils
pip install .
```

### Opción 3: Instalación en modo editable (Recomendada para desarrollo)

**Esta es la mejor opción si planeas modificar los módulos.** Los cambios que hagas se reflejarán instantáneamente en todos tus proyectos.

```bash
git clone https://github.com/TakedaTakeishi/python-utils.git
cd python-utils
pip install -e .
```

O si ya tienes el repositorio clonado:

```bash
cd ruta/a/python-utils
pip install -e .
```

El flag `-e` significa "editable" y crea un enlace simbólico en lugar de copiar los archivos.

---

## Uso Básico

Una vez instalado, puedes importar los módulos de dos formas:

### Forma 1: Importar desde el paquete principal (Recomendada)

```python
from python_utils import input_validado, eleccion, Menu, Opcion

# Usar input_validado
edad = input_validado("Ingresa tu edad", tipo="entero")

# Crear un menú
class MiOpcion(Opcion):
    def ejecutar(self):
        print("¡Hola mundo!")

menu = Menu([MiOpcion("Saludar")], titulo="Mi Menú")
menu.iniciar()
```

### Forma 2: Importar módulos específicos

```python
from python_utils.funciones_estandar import input_validado, describe_el_error
from python_utils.menu import Menu, Opcion, OpcionSubmenu
from python_utils.imagen import Imagen
from python_utils.algoritmo_kmeans import KMeans
```

### Forma 3: Importar todo el módulo

```python
import python_utils.funciones_estandar as fe

edad = fe.input_validado("Ingresa tu edad", tipo="entero")
```

---

## Modo Desarrollo (Editable)

El modo editable es **la forma más conveniente** de trabajar con estos módulos si planeas mejorarlos o adaptarlos.

### ¿Por qué usar modo editable?

- **Sin copiar archivos**: No necesitas copiar `funciones_estandar.py` a cada proyecto
- **Cambios instantáneos**: Si editas un módulo, todos los proyectos que lo usen ven los cambios inmediatamente
- **Un solo lugar**: Mantienes una sola copia del código fuente
- **Fácil de actualizar**: Solo haces `git pull` para obtener las últimas mejoras

### Configuración paso a paso

1. **Clona el repositorio en un lugar fijo** (recomendado: `~/projects/python-utils` o similar)

```bash
cd ~/projects  # o donde prefieras
git clone https://github.com/TakedaTakeishi/python-utils.git
cd python-utils
```

2. **Instala en modo editable en tu entorno virtual**

```bash
# Crear y activar entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows

# Instalar en modo editable
pip install -e .
```

3. **Usa en cualquier proyecto**

Ahora, en **cualquier** proyecto que use el mismo entorno virtual, puedes importar:

```python
from python_utils import input_validado, Menu
```

4. **Edita y prueba**

Si modificas `src/python_utils/funciones_estandar.py`, los cambios están disponibles inmediatamente en todos tus proyectos. No necesitas reinstalar.

### Múltiples proyectos con el mismo entorno

Si usas el mismo entorno virtual para varios proyectos, todos tendrán acceso a `python-utils` automáticamente.

### Múltiples entornos virtuales

Si usas diferentes entornos virtuales para diferentes proyectos, necesitas instalar en modo editable en cada uno:

```bash
# En cada entorno virtual
cd ruta/a/python-utils
pip install -e .
```

---

## Estructura del Paquete

```
python-utils/
├── src/
│   └── python_utils/           # Paquete principal
│       ├── __init__.py         # Exports convenientes
│       ├── funciones_estandar.py  # Utilidades principales
│       ├── menu.py             # Sistema de menús OOP
│       ├── utilidades.py       # Utilidades simples
│       ├── funciones_PDI.py    # Procesamiento de imágenes
│       ├── imagen.py           # Clase Imagen
│       ├── color.py            # Manejo de colores
│       ├── algoritmo_cadena.py # Algoritmo de la cadena
│       ├── algoritmo_kmeans.py # K-means
│       ├── cluster.py          # Clustering
│       ├── punto.py            # Clase Punto
│       ├── plano.py            # Clase Plano
│       ├── espacio_base.py     # Espacio geométrico
│       ├── matriz_distancia.py # Matrices de distancia
│       ├── maquina_turing.py   # Máquina de Turing
│       ├── cargador_maquinas.py# Cargador de máquinas
│       ├── perceptron.py       # Perceptrón
│       ├── helper_RNAP.py      # Helper para redes neuronales
│       ├── stopwords.py        # Stopwords en español
│       ├── preprocesamiento.py # Preprocesamiento de texto
│       ├── almacen_datos.py    # Almacenamiento de datos
│       ├── visualizadores.py   # Visualizadores genéricos
│       └── visualizador_kmeans.py # Visualizador K-means
├── pyproject.toml              # Configuración del paquete
├── README.md                   # Documentación principal
├── GUIA_INSTALACION.md         # Esta guía
└── LICENSE                     # Licencia MIT
```

---

## Ejemplos de Uso

### Ejemplo 1: Validación de entrada

```python
from python_utils import input_validado, eleccion

# Validar número entero
edad = input_validado("Ingresa tu edad", tipo="entero")

# Validar número decimal
precio = input_validado("Ingresa el precio", tipo="decimal")

# Validar rango
calificacion = input_validado(
    "Ingresa tu calificación (0-10)",
    tipo="rango_entero",
    limites=(0, 10)
)

# Pregunta sí/no
continuar = eleccion("¿Deseas continuar?")
if continuar:
    print("Continuando...")
```

### Ejemplo 2: Sistema de menús

```python
from python_utils import Menu, Opcion, OpcionSubmenu

class Saludar(Opcion):
    def ejecutar(self):
        print("¡Hola mundo!")

class Despedir(Opcion):
    def ejecutar(self):
        print("¡Adiós!")

# Menú principal
menu_principal = Menu(
    [Saludar("Saludar"), Despedir("Despedir")],
    titulo="Mi Aplicación",
    texto_eleccion="Elige una opción"
)

menu_principal.iniciar()
```

### Ejemplo 3: Selectores de archivo

```python
from python_utils import seleccionar_imagen, seleccionar_csv

# Seleccionar imagen
imagen_path = seleccionar_imagen("Elige una imagen")
if imagen_path:
    print(f"Imagen seleccionada: {imagen_path}")

# Seleccionar CSV
csv_path = seleccionar_csv("Elige un archivo CSV")
if csv_path:
    print(f"CSV seleccionado: {csv_path}")
```

### Ejemplo 4: Manejo de errores

```python
from python_utils import describe_el_error, try_except

# Uso manual
try:
    resultado = 10 / 0
except Exception as e:
    describe_el_error(e)

# Uso como decorador
@try_except
def dividir(a, b):
    return a / b

resultado = dividir(10, 0)  # Imprime error y retorna None
```

### Ejemplo 5: Cronómetro

```python
from python_utils import cronometro

@cronometro
def proceso_lento():
    import time
    time.sleep(2)
    return "Listo"

proceso_lento()  # Imprime: proceso_lento tomó 2.001234 segundos
```

---

## Solución de Problemas

### Error: "No module named 'python_utils'"

**Causa**: El paquete no está instalado o no está en el entorno virtual activo.

**Solución**:
```bash
# Verifica que estás en el entorno virtual correcto
which python  # Linux/Mac
where python  # Windows

# Instala el paquete
pip install python-utils
# o en modo editable
pip install -e .
```

### Error: "ModuleNotFoundError: No module named 'cv2'"

**Causa**: Estás usando módulos de imágenes sin instalar las dependencias opcionales.

**Solución**:
```bash
pip install "python-utils[imagenes]"
# o
pip install opencv-python numpy matplotlib
```

### Los cambios en modo editable no se reflejan

**Causa**: Python puede estar cacheando los módulos.

**Solución**:
```python
# En tu script, fuerza la recarga
import importlib
import python_utils.funciones_estandar as fe
importlib.reload(fe)
```

O simplemente reinicia el intérprete de Python.

### Error al instalar desde GitHub

**Causa**: Git no está instalado o la URL es incorrecta.

**Solución**:
```bash
# Verifica que git está instalado
git --version

# Instala git si es necesario
# Windows: https://git-scm.com/download/win
# Mac: brew install git
# Linux: sudo apt install git
```

---

## Actualización

### Si instalaste desde GitHub

```bash
pip install --upgrade git+https://github.com/TakedaTakeishi/python-utils.git
```

### Si clonaste el repositorio

```bash
cd ruta/a/python-utils
git pull
pip install --upgrade .  # o pip install -e . si estás en modo editable
```

En modo editable, solo necesitas hacer `git pull` y los cambios estarán disponibles inmediatamente.

---

## Desinstalación

```bash
pip uninstall python-utils
```

---

## Contribuir

Si encuentras bugs o quieres agregar mejoras:

1. Haz un fork del repositorio
2. Crea una rama para tu feature: `git checkout -b mi-mejora`
3. Haz tus cambios y commitea: `git commit -am "Agrega mejora X"`
4. Push a la rama: `git push origin mi-mejora`
5. Abre un Pull Request en GitHub

---

## Soporte

Si tienes problemas o preguntas:

- Abre un issue en GitHub: https://github.com/TakedaTakeishi/python-utils/issues
- Revisa la documentación en el README.md

---

## Licencia

Este proyecto está bajo la licencia MIT. Ver el archivo `LICENSE` para más detalles.
