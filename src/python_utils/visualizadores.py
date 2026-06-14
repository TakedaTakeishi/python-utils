"""
Clases VisualizadorImagenes y VisualizadorEspacial según especificaciones del módulo base.

VISUALIZADOR IMAGENES:
- Se dedica exclusivamente a la presentación de instancias de Imagen
- mostrar_imagen_unica(): Presenta una sola imagen ocupando todo el espacio
- mostrar_multiples_imagenes(): Organiza múltiples imágenes en rejilla

VISUALIZADOR ESPACIAL:
- Representa puntos en espacios 2D y 3D sin imagen de fondo
- presentar_puntos_2d(): Visualiza puntos en espacio 2D usando coordenadas (x,y)
- presentar_puntos_3d_rgb(): Visualiza en 3D donde X,Y,Z corresponden a R,G,B
- Opciones de visualización configurables
"""

import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from typing import List, Optional, Tuple, Dict, Any, Union
from .imagen import Imagen
from .punto import Punto, PuntoImagen
from .cluster import Cluster


class VisualizadorImagenes:
    """
    Clase dedicada exclusivamente a la presentación de una o varias 
    instancias de la Clase Imagen en una ventana gráfica.
    
    ESPECIFICACIÓN: Según módulo base
    """
    
    def __init__(self):
        """Inicializa el visualizador."""
        self._ventanas_abiertas = []
        self._configuracion = {
            'redimensionar_ventanas': True,
            'mantener_aspecto': True,
            'padding_grid': 10,
            'color_fondo_grid': (240, 240, 240)
        }
    
    def mostrar_imagen_unica(self, imagen: Imagen, titulo: str = "Imagen"):
        """
        Presenta una sola instancia de la Clase Imagen.
        La ventana debe mostrar esta imagen ocupando todo el espacio disponible
        y gestionar su cierre.
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            imagen: Instancia de Imagen a mostrar
            titulo: Título de la ventana
        """
        # Convertir de RGB a BGR para OpenCV
        imagen_bgr = cv.cvtColor(imagen.matriz_rgb, cv.COLOR_RGB2BGR)
        
        # Crear ventana con opciones configurables
        cv.namedWindow(titulo, cv.WINDOW_AUTOSIZE if not self._configuracion['redimensionar_ventanas'] 
                      else cv.WINDOW_NORMAL)
        
        # Mostrar imagen
        cv.imshow(titulo, imagen_bgr)
        self._ventanas_abiertas.append(titulo)
        
        # Información en consola
        print(f"Mostrando '{titulo}' ({imagen.ancho}x{imagen.alto})")
        print("Controles: Presione cualquier tecla para cerrar, ESC para cerrar todas las ventanas")
        
        # Esperar interacción del usuario
        key = cv.waitKey(0) & 0xFF
        
        # Cerrar ventana específica o todas
        if key == 27:  # ESC
            self.cerrar_todas_las_ventanas()
        else:
            cv.destroyWindow(titulo)
            if titulo in self._ventanas_abiertas:
                self._ventanas_abiertas.remove(titulo)
    
    def mostrar_multiples_imagenes(self, 
                                  lista_imagenes: List[Imagen], 
                                  titulos: Optional[List[str]] = None):
        """
        Presenta una lista de instancias de la Clase Imagen en una misma ventana.
        La ventana debe organizar las imágenes (en una rejilla) y ajustar su tamaño
        dinámicamente para acomodarlas.
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            lista_imagenes: Lista de imágenes a mostrar
            titulos: Títulos opcionales para cada imagen
        """
        if not lista_imagenes:
            print("Error: No hay imágenes para mostrar")
            return
        
        n_imagenes = len(lista_imagenes)
        
        # Generar títulos si no se proporcionan
        if titulos is None:
            titulos = [f"Imagen {i+1}" for i in range(n_imagenes)]
        elif len(titulos) < n_imagenes:
            # Completar títulos faltantes
            titulos.extend([f"Imagen {i+1}" for i in range(len(titulos), n_imagenes)])
        
        # Calcular el layout de la rejilla óptimo
        cols = int(np.ceil(np.sqrt(n_imagenes)))
        rows = int(np.ceil(n_imagenes / cols))
        
        # Obtener dimensiones máximas para normalización
        max_alto = max(img.alto for img in lista_imagenes)
        max_ancho = max(img.ancho for img in lista_imagenes)
        
        # Configuración de la rejilla
        padding = self._configuracion['padding_grid']
        espacio_titulo = 40  # Espacio para el título de cada imagen
        
        # Calcular dimensiones del lienzo
        lienzo_alto = rows * (max_alto + espacio_titulo) + (rows + 1) * padding
        lienzo_ancho = cols * max_ancho + (cols + 1) * padding
        
        # Crear lienzo con color de fondo
        color_fondo = self._configuracion['color_fondo_grid']
        lienzo = np.full((lienzo_alto, lienzo_ancho, 3), color_fondo, dtype=np.uint8)
        
        # Colocar cada imagen en la rejilla
        for idx, (imagen, titulo) in enumerate(zip(lista_imagenes, titulos)):
            if idx >= n_imagenes:
                break
                
            row = idx // cols
            col = idx % cols
            
            # Calcular posición en el lienzo
            y_inicio = row * (max_alto + espacio_titulo) + (row + 1) * padding + espacio_titulo
            x_inicio = col * max_ancho + (col + 1) * padding
            
            # Centrar imagen si es más pequeña que el espacio asignado
            offset_x = (max_ancho - imagen.ancho) // 2
            offset_y = (max_alto - imagen.alto) // 2
            
            x_pos = x_inicio + offset_x
            y_pos = y_inicio + offset_y
            
            # Convertir imagen a BGR
            imagen_bgr = cv.cvtColor(imagen.matriz_rgb, cv.COLOR_RGB2BGR)
            
            # Colocar imagen en el lienzo
            y_fin = y_pos + imagen.alto
            x_fin = x_pos + imagen.ancho
            
            try:
                lienzo[y_pos:y_fin, x_pos:x_fin] = imagen_bgr
            except ValueError as e:
                print(f"Advertencia: No se pudo colocar imagen {idx+1}: {e}")
                continue
            
            # Agregar título
            posicion_texto = (x_inicio + 5, y_inicio - 15)
            cv.putText(lienzo, titulo, posicion_texto, 
                      cv.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1, cv.LINE_AA)
            
            # Agregar información de dimensiones
            info_dim = f"{imagen.ancho}x{imagen.alto}"
            posicion_info = (x_inicio + 5, y_inicio - 5)
            cv.putText(lienzo, info_dim, posicion_info,
                      cv.FONT_HERSHEY_SIMPLEX, 0.4, (100, 100, 100), 1, cv.LINE_AA)
        
        # Mostrar el lienzo completo
        titulo_ventana = f"Múltiples Imágenes ({n_imagenes})"
        cv.namedWindow(titulo_ventana, cv.WINDOW_NORMAL)
        cv.imshow(titulo_ventana, lienzo)
        self._ventanas_abiertas.append(titulo_ventana)
        
        print(f"Mostrando {n_imagenes} imágenes en rejilla {rows}x{cols}")
        print("Controles: Presione cualquier tecla para cerrar, ESC para cerrar todas")
        
        # Esperar interacción
        key = cv.waitKey(0) & 0xFF
        if key == 27:  # ESC
            self.cerrar_todas_las_ventanas()
        else:
            cv.destroyWindow(titulo_ventana)
            if titulo_ventana in self._ventanas_abiertas:
                self._ventanas_abiertas.remove(titulo_ventana)
    
    def cerrar_todas_las_ventanas(self):
        """Cierra todas las ventanas abiertas por el visualizador."""
        cv.destroyAllWindows()
        self._ventanas_abiertas.clear()
        print("Todas las ventanas del visualizador han sido cerradas")
    
    def configurar(self, **opciones):
        """
        Configura opciones del visualizador.
        
        Args:
            redimensionar_ventanas: bool - Permitir redimensionar ventanas
            mantener_aspecto: bool - Mantener relación de aspecto
            padding_grid: int - Espaciado en rejilla
            color_fondo_grid: tuple - Color de fondo para rejillas
        """
        self._configuracion.update(opciones)
        print(f"Configuración actualizada: {opciones}")


class VisualizadorEspacial:
    """
    Representa y permite interactuar con puntos en espacios 2D y 3D,
    sin necesidad de una imagen de fondo.
    
    ESPECIFICACIÓN: Según módulo base - nombre más específico
    """
    
    def __init__(self):
        """Inicializa el visualizador espacial."""
        self._configuraciones_cluster = {}  # Configuraciones por cluster
        self._configuracion_global = {
            'estilo_matplotlib': 'seaborn-v0_8-whitegrid',
            'tamaño_figura_2d': (10, 8),
            'tamaño_figura_3d': (12, 9),
            'mostrar_grid': True,
            'mostrar_leyenda': True
        }
        
        # Configurar estilo por defecto
        plt.style.use(self._configuracion_global['estilo_matplotlib'])
    
    def presentar_puntos_2d(self, puntos_con_color: Union[List[Union[Punto, PuntoImagen]], 
                                                         List[Cluster],
                                                         Dict[str, List[Union[Punto, PuntoImagen]]]]):
        """
        Visualiza los puntos en un espacio 2D usando sus coordenadas (x,y).
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            puntos_con_color: Puntos a visualizar. Puede ser:
                            - Lista de puntos
                            - Lista de clusters 
                            - Diccionario {nombre: lista_puntos}
        """
        fig, ax = plt.subplots(figsize=self._configuracion_global['tamaño_figura_2d'])
        
        # Procesar diferentes tipos de entrada
        if isinstance(puntos_con_color, dict):
            # Diccionario con nombres y listas de puntos
            for nombre, puntos in puntos_con_color.items():
                self._dibujar_puntos_2d(ax, puntos, nombre)
        
        elif isinstance(puntos_con_color, list) and puntos_con_color:
            if isinstance(puntos_con_color[0], Cluster):
                # Lista de clusters
                for cluster in puntos_con_color:
                    self._dibujar_puntos_2d(ax, cluster.puntos, cluster.nombre)
            else:
                # Lista simple de puntos
                self._dibujar_puntos_2d(ax, puntos_con_color, "Puntos")
        
        # Configurar gráfico
        ax.set_xlabel('Coordenada X')
        ax.set_ylabel('Coordenada Y')
        ax.set_title('Visualización 2D de Puntos')
        
        if self._configuracion_global['mostrar_grid']:
            ax.grid(True, alpha=0.3)
        
        if self._configuracion_global['mostrar_leyenda']:
            ax.legend()
        
        plt.tight_layout()
        plt.show()
    
    def presentar_puntos_3d_rgb(self, puntos_con_color: Union[List[PuntoImagen], 
                                                            List[Cluster],
                                                            Dict[str, List[PuntoImagen]]]):
        """
        Visualiza los puntos en un espacio 3D donde los ejes X, Y, Z 
        corresponden a los valores R, G, B de cada punto.
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            puntos_con_color: PuntoImagen a visualizar en espacio RGB
        """
        fig = plt.figure(figsize=self._configuracion_global['tamaño_figura_3d'])
        ax = fig.add_subplot(111, projection='3d')
        
        # Procesar diferentes tipos de entrada
        if isinstance(puntos_con_color, dict):
            # Diccionario con nombres y listas de puntos
            for nombre, puntos in puntos_con_color.items():
                self._dibujar_puntos_3d_rgb(ax, puntos, nombre)
        
        elif isinstance(puntos_con_color, list) and puntos_con_color:
            if isinstance(puntos_con_color[0], Cluster):
                # Lista de clusters
                for cluster in puntos_con_color:
                    # Filtrar solo PuntoImagen
                    puntos_imagen = [p for p in cluster.puntos if isinstance(p, PuntoImagen)]
                    if puntos_imagen:
                        self._dibujar_puntos_3d_rgb(ax, puntos_imagen, cluster.nombre)
            else:
                # Lista simple de puntos
                puntos_imagen = [p for p in puntos_con_color if isinstance(p, PuntoImagen)]
                if puntos_imagen:
                    self._dibujar_puntos_3d_rgb(ax, puntos_imagen, "Puntos RGB")
        
        # Configurar gráfico 3D
        ax.set_xlabel('Rojo (R)')
        ax.set_ylabel('Verde (G)')
        ax.set_zlabel('Azul (B)')
        ax.set_title('Visualización 3D en Espacio RGB')
        
        # Establecer límites RGB [0, 255]
        ax.set_xlim(0, 255)
        ax.set_ylim(0, 255)
        ax.set_zlim(0, 255)
        
        if self._configuracion_global['mostrar_leyenda']:
            ax.legend()
        
        plt.tight_layout()
        plt.show()
    
    def _dibujar_puntos_2d(self, ax, puntos: List[Union[Punto, PuntoImagen]], nombre: str):
        """Dibuja puntos en un gráfico 2D."""
        if not puntos:
            return
        
        # Extraer coordenadas
        xs = [p.x for p in puntos]
        ys = [p.y for p in puntos]
        
        # Configuración del cluster o usar por defecto
        config = self._configuraciones_cluster.get(nombre, {})
        
        color = config.get('color', 'auto')
        forma = config.get('forma', 'circulo')
        tamaño = config.get('tamaño', 50)
        
        # Mapear formas de matplotlib
        marcador_map = {
            'circulo': 'o',
            'cuadrado': 's', 
            'triangulo': '^',
            'cruz': '+',
            'x': 'x',
            'diamante': 'D'
        }
        marcador = marcador_map.get(forma, 'o')
        
        # Dibujar puntos
        if color == 'auto':
            # Color automático usando colores del punto si están disponibles
            if hasattr(puntos[0], 'color_rgb') and puntos[0].color_rgb != (0, 0, 0):
                colores = [np.array(p.color_rgb) / 255.0 for p in puntos]
                ax.scatter(xs, ys, c=colores, marker=marcador, s=tamaño, 
                          label=nombre, alpha=0.7, edgecolors='black', linewidth=0.5)
            else:
                ax.scatter(xs, ys, marker=marcador, s=tamaño, label=nombre, alpha=0.7)
        else:
            ax.scatter(xs, ys, c=color, marker=marcador, s=tamaño, label=nombre, alpha=0.7)
    
    def _dibujar_puntos_3d_rgb(self, ax, puntos: List[PuntoImagen], nombre: str):
        """Dibuja PuntoImagen en un gráfico 3D RGB."""
        if not puntos:
            return
        
        # Extraer valores RGB
        rs = [p.color_RGB[0] for p in puntos]
        gs = [p.color_RGB[1] for p in puntos]
        bs = [p.color_RGB[2] for p in puntos]
        
        # Usar colores reales RGB para visualización
        colores = [p.color_RGB / 255.0 for p in puntos]
        
        # Configuración del cluster
        config = self._configuraciones_cluster.get(nombre, {})
        tamaño = config.get('tamaño', 50)
        forma = config.get('forma', 'circulo')
        
        marcador_map = {'circulo': 'o', 'cuadrado': 's', 'triangulo': '^'}
        marcador = marcador_map.get(forma, 'o')
        
        # Dibujar puntos 3D
        ax.scatter(rs, gs, bs, c=colores, marker=marcador, s=tamaño, 
                  label=nombre, alpha=0.8, edgecolors='black', linewidth=0.5)
    
    def configurar_apariencia(self, cluster_nombre: str, 
                             forma: str = 'circulo', 
                             color: str = 'auto', 
                             tamaño: int = 50):
        """
        Permite cambiar la forma y el color de los puntos asociados a un cluster específico.
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            cluster_nombre: Nombre del cluster a configurar
            forma: Forma del marcador ('circulo', 'cuadrado', 'triangulo', 'cruz', 'x', 'diamante')
            color: Color del marcador (nombre, hex, o 'auto' para usar color del punto)
            tamaño: Tamaño del marcador
        """
        self._configuraciones_cluster[cluster_nombre] = {
            'forma': forma,
            'color': color,
            'tamaño': tamaño
        }
        print(f"Configuración actualizada para cluster '{cluster_nombre}': "
              f"forma={forma}, color={color}, tamaño={tamaño}")
    
    def dibujar_lineas(self, puntos_inicio: List[Union[Punto, PuntoImagen]], 
                      puntos_fin: List[Union[Punto, PuntoImagen]], 
                      color: Tuple[float, float, float] = (0.5, 0.5, 0.5), 
                      grosor: float = 1.0,
                      en_3d: bool = False):
        """
        Dibuja líneas entre puntos específicos en el espacio.
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            puntos_inicio, puntos_fin: Listas de puntos para conectar
            color: Color RGB normalizado [0,1]
            grosor: Grosor de las líneas
            en_3d: Si dibujar en espacio 3D RGB o 2D espacial
        """
        if len(puntos_inicio) != len(puntos_fin):
            print("Advertencia: Las listas de puntos tienen diferentes longitudes")
            return
        
        if en_3d:
            fig = plt.figure(figsize=self._configuracion_global['tamaño_figura_3d'])
            ax = fig.add_subplot(111, projection='3d')
            
            for p1, p2 in zip(puntos_inicio, puntos_fin):
                if isinstance(p1, PuntoImagen) and isinstance(p2, PuntoImagen):
                    ax.plot([p1.color_RGB[0], p2.color_RGB[0]], 
                           [p1.color_RGB[1], p2.color_RGB[1]], 
                           [p1.color_RGB[2], p2.color_RGB[2]], 
                           color=color, linewidth=grosor)
            
            ax.set_xlabel('Rojo (R)')
            ax.set_ylabel('Verde (G)')
            ax.set_zlabel('Azul (B)')
            ax.set_title('Conexiones en Espacio RGB 3D')
        else:
            fig, ax = plt.subplots(figsize=self._configuracion_global['tamaño_figura_2d'])
            
            for p1, p2 in zip(puntos_inicio, puntos_fin):
                ax.plot([p1.x, p2.x], [p1.y, p2.y], color=color, linewidth=grosor)
            
            ax.set_xlabel('Coordenada X')
            ax.set_ylabel('Coordenada Y')
            ax.set_title('Conexiones en Espacio 2D')
        
        plt.tight_layout()
        plt.show()
    
    def acotar_espacio(self, eje: str, min_val: float, max_val: float):
        """
        Permite establecer los límites de los ejes para ambos espacios (2D y 3D).
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            eje: Eje a acotar ('x', 'y', 'z')
            min_val, max_val: Valores mínimo y máximo
        """
        if not hasattr(self, '_limites_personalizados'):
            self._limites_personalizados = {}
        
        self._limites_personalizados[eje] = (min_val, max_val)
        print(f"Límites del eje {eje} establecidos: [{min_val}, {max_val}]")
    
    def dibujar_formas_basicas(self, forma: str, propiedades: Dict[str, Any], 
                              espacio: str = '2d'):
        """
        Permite dibujar formas geométricas básicas (elipses, cubos) en cualquiera 
        de los espacios (2D o 3D).
        
        ESPECIFICACIÓN: Según módulo base
        
        Args:
            forma: Tipo de forma ('elipse', 'rectangulo', 'cubo', 'esfera')
            propiedades: Diccionario con propiedades específicas de la forma
            espacio: '2d' o '3d'
        """
        if espacio == '2d':
            fig, ax = plt.subplots(figsize=self._configuracion_global['tamaño_figura_2d'])
            self._dibujar_forma_2d(ax, forma, propiedades)
            ax.set_xlabel('Coordenada X')
            ax.set_ylabel('Coordenada Y')
        else:
            fig = plt.figure(figsize=self._configuracion_global['tamaño_figura_3d'])
            ax = fig.add_subplot(111, projection='3d')
            self._dibujar_forma_3d(ax, forma, propiedades)
            ax.set_xlabel('Rojo (R)')
            ax.set_ylabel('Verde (G)')
            ax.set_zlabel('Azul (B)')
        
        ax.set_title(f'Forma {forma} en espacio {espacio.upper()}')
        plt.tight_layout()
        plt.show()
    
    def _dibujar_forma_2d(self, ax, forma: str, propiedades: Dict[str, Any]):
        """Dibuja formas básicas en 2D."""
        if forma == 'elipse':
            from matplotlib.patches import Ellipse
            centro = propiedades.get('centro', (0, 0))
            ancho = propiedades.get('ancho', 10)
            alto = propiedades.get('alto', 5)
            color = propiedades.get('color', 'blue')
            alpha = propiedades.get('alpha', 0.3)
            
            elipse = Ellipse(centro, ancho, alto, color=color, alpha=alpha)
            ax.add_patch(elipse)
            ax.set_xlim(centro[0] - ancho, centro[0] + ancho)
            ax.set_ylim(centro[1] - alto, centro[1] + alto)
        
        elif forma == 'rectangulo':
            from matplotlib.patches import Rectangle
            esquina = propiedades.get('esquina', (0, 0))
            ancho = propiedades.get('ancho', 10)
            alto = propiedades.get('alto', 5)
            color = propiedades.get('color', 'red')
            alpha = propiedades.get('alpha', 0.3)
            
            rect = Rectangle(esquina, ancho, alto, color=color, alpha=alpha)
            ax.add_patch(rect)
    
    def _dibujar_forma_3d(self, ax, forma: str, propiedades: Dict[str, Any]):
        """Dibuja formas básicas en 3D."""
        if forma == 'esfera':
            centro = propiedades.get('centro', (128, 128, 128))
            radio = propiedades.get('radio', 50)
            color = propiedades.get('color', 'blue')
            alpha = propiedades.get('alpha', 0.3)
            
            # Crear esfera
            u = np.linspace(0, 2 * np.pi, 20)
            v = np.linspace(0, np.pi, 20)
            x = centro[0] + radio * np.outer(np.cos(u), np.sin(v))
            y = centro[1] + radio * np.outer(np.sin(u), np.sin(v))
            z = centro[2] + radio * np.outer(np.ones(np.size(u)), np.cos(v))
            
            ax.plot_surface(x, y, z, color=color, alpha=alpha)


# FUNCIONES DE UTILIDAD
def visualizar_algoritmo_resultado(puntos: List[Union[Punto, PuntoImagen]], 
                                  clusters: List[Cluster], 
                                  centroides: Optional[List[Union[Punto, PuntoImagen]]] = None,
                                  mostrar_2d: bool = True, 
                                  mostrar_3d: bool = True):
    """
    Función de conveniencia para visualizar resultados de algoritmos de clustering.
    
    Args:
        puntos: Puntos originales
        clusters: Clusters formados
        centroides: Centroides opcionales
        mostrar_2d: Si mostrar visualización 2D
        mostrar_3d: Si mostrar visualización 3D RGB
    """
    visualizador = VisualizadorEspacial()
    
    if mostrar_2d:
        print("Mostrando visualización 2D...")
        visualizador.presentar_puntos_2d(clusters)
    
    if mostrar_3d and any(isinstance(p, PuntoImagen) for cluster in clusters for p in cluster.puntos):
        print("Mostrando visualización 3D RGB...")
        visualizador.presentar_puntos_3d_rgb(clusters)
    
    print("Visualización completada")