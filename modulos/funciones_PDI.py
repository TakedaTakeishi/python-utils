import cv2 as cv
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


# Función implementada. Ojo no la que usamos finalmente
def convertir_a_gris(imagen):
    dimensiones = imagen.shape
    alto = dimensiones[0]
    ancho = dimensiones[1]
    b, g, r = cv.split(imagen)
    gris = np.zeros((alto, ancho), np.uint8) 
    for i in range(alto):
        for j in range(ancho):
            gris[i,j] = 0.2989 * r[i,j] + 0.5870 * g[i,j] + 0.114 * b[i,j]
        print()
    return gris

# Función implementada. Ojo no la que usamos finalmente
def histograma(image, is_gray=False):
    plt.figure(figsize=(10, 4))
    
    if is_gray:
        # Histograma para imagen en escala de grises
        hist = cv.calcHist([image], [0], None, [256], [0, 256])
        plt.plot(hist, color='gray')
        plt.xlim([0, 256])
        plt.title('Histograma - Escala de Grises')
    else:
        # Histograma para imagen en color (RGB)
        colors = ('b', 'g', 'r')
        for i, color in enumerate(colors):
            hist = cv.calcHist([image], [i], None, [256], [0, 256])
            plt.plot(hist, color=color)
        plt.xlim([0, 256])
        plt.title('Histograma - RGB')
    
    plt.xlabel('Intensidad de píxel')
    plt.ylabel('Número de píxeles')
    plt.show()


def imprimir_elementos_matriz(matriz, espaciado=3):
    """
    Imprime una matriz de manera elegante y controlada.
    
    Args:
    matriz: La matriz a imprimir (numpy array)
    max_elementos: Número máximo de elementos totales para usar formato bonito
    nombre: Nombre identificativo para la matriz
    espaciado: Número de espacios para la indentación
    
    Returns:
    None
    """
    # Obtenemos las dimensiones y el total de elementos
    dimensiones = matriz.shape
    total_elementos = np.prod(dimensiones)
    max_elementos = max(dimensiones[0], dimensiones[1])
    
    # Creamos el espaciado para la indentación
    indent = " " * espaciado
    
    # Imprimimos la información básica
    #print(f"\n{nombre}:")
    #print(f"{indent}Dimensiones: {dimensiones}")
    #print(f"{indent}Tipo de datos: {matriz.dtype}")
    print(f"{indent}Total elementos: {total_elementos}")
    
    # Decidimos el método de impresión basado en el tamaño
    if max_elementos <= 100:
        # Impresión bonita para matrices pequeñas
        print(f"{indent}Contenido:")
        
        # Manejamos diferentes dimensiones
        if len(dimensiones) == 1:  # Vector 1D
            print(indent, end="")
            for i in range(dimensiones[0]):
                print(f"{matriz[i]:3}", end=" ") # Con :3 indicamos el espacio que debe haber después, e intentará alineralos a ese espacio
            print()  # Nueva línea al final
            
        elif len(dimensiones) == 2:  # Matriz 2D
            for i in range(dimensiones[0]):
                print(indent, end="")
                for j in range(dimensiones[1]):
                    print(f"{matriz[i, j]:3}", end=" ")
                print()
                
        elif len(dimensiones) == 3:  # Matriz 3D (como imágenes a color)
            for k in range(dimensiones[2]):
                print(f"{indent}Canal {k}:")
                for i in range(dimensiones[0]):
                    print(indent, end="")
                    for j in range(dimensiones[1]):
                        print(f"{matriz[i, j, k]:3}", end=" ")
                    print()
                if k < dimensiones[2] - 1:  # Si no es el último canal
                    print()
    else:
        # Para matrices grandes, usamos el print normal de numpy
        print("Contenido (formato resumido debido al tamaño):")
        print(matriz)


def imprimir_matriz(imagen, titulo="Imagen"):
    """
    Imprime información detallada sobre una matriz de imagen.
    Funciona tanto para imágenes en escala de grises como para imágenes a color.
    
    Args:
    imagen: Matriz numpy que representa la imagen
    titulo: Título para identificar la imagen en la salida
    """
    print(f"\n=== {titulo} ===")
    print(f"Dimensiones: {imagen.shape}") # Utiliza shape para saber las dimensiones de la matriz
    print(f"Tipo de datos: {imagen.dtype}")
    alto = imagen.shape[0]
    ancho = imagen.shape[1]
    if len(imagen.shape) == 2:
        print("Tipo: Imagen en escala de grises")
        print(f"Alto: {alto} píxeles")
        print(f"Ancho: {ancho} píxeles")
        print("\nValores de la imagen gris:")
        imprimir_elementos_matriz(imagen) # Imprime desde el principio hasta su máximo
        
    elif len(imagen.shape) == 3:
        canales = imagen.shape[2]
        print("Tipo: Imagen a color (BGR)")
        print(f"Alto: {alto} píxeles")
        print(f"Ancho: {ancho} píxeles")
        print(f"Canales: {canales}")
        #imprimir_elementos_matriz(imagen)
        
        print("\nEjemplo de valores (primer píxel):")
        print(f"B: {imagen[0,0,0]}")
        print(f"G: {imagen[0,0,1]}")
        print(f"R: {imagen[0,0,2]}")
        
        # Mostrar cada canal por separado
        b, g, r = cv.split(imagen)
        print("\nPíxeles de cada canal:")
        print("Canal Azul (B):")
        imprimir_elementos_matriz(b)
        print("\nCanal Verde (G):")
        imprimir_elementos_matriz(g)
        print("\nCanal Rojo (R):")
        imprimir_elementos_matriz(r)

def es_gris(img):
    """
    Determina si una imagen está en escala de grises.
    
    Args:
        img: Imagen en formato numpy array (formato OpenCV)
    
    Returns:
        bool: True si la imagen está en escala de grises, False si es a color o hay error
    """
    try:
        # Verificar que la imagen no esté vacía
        if img is None or img.size == 0:
            print("Error: Imagen vacía o inválida")
            return False
            
        # Obtener la forma (shape) de la imagen
        if len(img.shape) == 2:
            # Si la imagen tiene solo 2 dimensiones, es definitivamente gris
            return True
        elif len(img.shape) == 3:
            # Si tiene 3 dimensiones, verificamos los canales
            if img.shape[2] == 1:
                # Si solo tiene 1 canal, es gris
                return True
            elif img.shape[2] == 3:
                # Si tiene 3 canales, verificamos si todos los canales son iguales
                # Separamos los canales
                b, g, r = cv.split(img)
                # Comparamos si todos los canales son iguales
                if (b == g).all() and (b == r).all():
                    return True
                return False
            else:
                print("Error: Formato de imagen no soportado")
                return False
        else:
            print("Error: Dimensiones de imagen no válidas")
            return False
            
    except Exception as e:
        print(f"Error al analizar la imagen: {str(e)}")
        return False

def prueba(tipo, alto, ancho):
    if tipo == 'Gris' or tipo == 'gris':
        np.zeros((alto, ancho), np.uint8) #Unit 8 es un entero sin signo de 0 a 255

# Usar la carpeta img
def imagen_Dir(imagen_nombre):
    # Carpeta actual
    current_directory = Path.cwd()
    folder_name = 'img'
    # Directorio/img
    target_folder = current_directory / folder_name
    if not target_folder.exists():
        target_folder.mkdir()
        print(f"La carpeta ha sido creada: {target_folder}")
        
    archivo_ruta = target_folder / imagen_nombre
    #print(f"Ruta de la base: {archivo_ruta}")
    return archivo_ruta

# Función para validar las entradas.
def input_validado(texto, opcion, limites = None):
    while True:
        match(opcion):
            case 1:
                try:
                    # Validar números
                    variable = int(input(texto)) 
                    return variable
                except ValueError:
                    print(">>>¿Es número?>>>")
            case 2:
                try: # Validar float
                    variable = float(input(texto)) 
                    return variable
                except ValueError:
                    print(">>>¿Es número?>>>")
            case 3: # Validar reglas
                variable = input_validado(texto, 1)
                if(limites[0] <= variable <= limites[1]):
                    return True, variable
                else:
                    print(">>>No esta dentro del rango")
                    return False, variable
            case 4: # Validar texto: no vacío
                #Quitamos saltos de línea y espacios con strip y luego lo convertimos a bool para saber si está vacío o no. Si no está vacío devuelve True.
                t = input(texto)
                if(bool(t.strip())):
                    return t
                else:
                    print(">>>No puede ser vacío")
            case 5: # Validar nombres
                Nombre = input_validado(texto,4) 
                if not(Nombre[0].isalpha()):
                    print(">>>El primer caracter debe ser letra")
                elif all(c.isalnum() or ' ' for c in Nombre):
                    # print(">>>Entrada correcta...")
                    return Nombre
                else:
                    print(">>>¿Es alfanumérico?")

# Función para crear un menú, con una opción para salir por defecto
def menu(texto_titulo, texto_eleccion, lista_opciones, salida = True):
    valido = False
    # Mientra no elijas un imput válido
    while not valido:
        i = 1
        # Imprime el título
        print(f"\n----------< {texto_titulo.upper()} >----------")
        # Imprime las opciones
        for opcion in lista_opciones:
            print(f'{i}. {opcion}')
            i+=1
        if salida:
            print('0. Salir')
            # Valida la elección de la elección
            rango = (0, i-1)
        else:
            rango = (1, i-1)
        valido, eleccion = input_validado(f"{texto_eleccion}:\nR: ", 3, rango)
    # Devuelve lo que eligió 
    return lista_opciones[eleccion-1] if eleccion!=0 else 'Salir'

