"""
Implementación OPTIMIZADA del algoritmo K-means para agrupamiento de puntos por color.

Esta versión evita crear matrices de distancias masivas y calcula distancias
on-the-fly solo cuando es necesario, permitiendo procesar imágenes completas.
"""

from typing import List, Dict, Tuple, Optional
import numpy as np
from modules.punto import PuntoImagen
from modules.imagen import Imagen
from modules.color import generar_color_para_scatter
from utils.funciones_estandar_V2 import cronometro
import random


class ResultadosKMeans:
    """
    Almacena los resultados y el historial del algoritmo K-means.
    
    Attributes:
        k: Número de clusters
        centroides_finales: Lista de PuntoImagen representando centroides finales
        grupos_finales: Asignación final de puntos a grupos
        historial_centroides: Lista con centroides de cada iteración
        historial_grupos: Lista con asignaciones de cada iteración
        num_iteraciones: Número total de iteraciones ejecutadas
        colores_clusters: Colores asignados a cada cluster para visualización
    """
    
    def __init__(self, k: int):
        self.k = k
        self.centroides_finales: List[PuntoImagen] = []
        self.grupos_finales: np.ndarray = None
        self.historial_centroides: List[List[PuntoImagen]] = []
        self.historial_grupos: List[np.ndarray] = []
        self.num_iteraciones = 0
        self.colores_clusters: List[str] = []
        self._generar_colores_clusters()
    
    def _generar_colores_clusters(self):
        """Genera colores únicos para cada cluster."""
        self.colores_clusters = []
        for i in range(self.k):
            color = generar_color_para_scatter(
                colores_existentes=self.colores_clusters,
                modo='primario_nuevo' if i < 10 else 'disimilar'
            )
            self.colores_clusters.append(color)
    
    def agregar_iteracion(self, centroides: List[PuntoImagen], grupos: np.ndarray):
        """Agrega una iteración al historial."""
        self.historial_centroides.append(centroides.copy())
        self.historial_grupos.append(grupos.copy())
        self.num_iteraciones = len(self.historial_centroides) - 1  # -1 por estado inicial
    
    def finalizar(self, centroides: List[PuntoImagen], grupos: np.ndarray):
        """Marca el resultado final del algoritmo."""
        self.centroides_finales = centroides
        self.grupos_finales = grupos
    
    def obtener_estadisticas(self) -> Dict:
        """Calcula estadísticas de los clusters finales."""
        if self.grupos_finales is None:
            return {}
        
        total_puntos = len(self.grupos_finales)
        estadisticas = {
            'k': self.k,
            'iteraciones': self.num_iteraciones,
            'total_puntos': total_puntos,
            'clusters': {}
        }
        
        for i in range(self.k):
            puntos_cluster = np.sum(self.grupos_finales == i)
            porcentaje = (puntos_cluster / total_puntos) * 100 if total_puntos > 0 else 0
            
            # Color RGB del centroide
            centroide = self.centroides_finales[i]
            color_rgb = centroide.color_RGB.astype(int).tolist()
            
            estadisticas['clusters'][i] = {
                'puntos': int(puntos_cluster),
                'porcentaje': round(porcentaje, 1),
                'color_rgb': color_rgb,
                'color_hex': self.colores_clusters[i]
            }
        
        return estadisticas

    def devolver_puntos(self, puntos_originales: List[PuntoImagen]) -> Dict[str, List[PuntoImagen]]:
        """
        Devuelve un diccionario con los puntos coloreados según el cluster al que pertenecen.
        
        Args:
            puntos_originales: Lista de PuntoImagen originales sin colorear por cluster
            
        Returns:
            Dict con 'puntos' y 'centroides', donde los puntos tienen el color de su cluster
        """
        if self.grupos_finales is None:
            raise ValueError("El algoritmo K-means no ha finalizado. No hay asignaciones de grupos.")
        
        if len(puntos_originales) != len(self.grupos_finales):
            raise ValueError("El número de puntos originales no coincide con las asignaciones de grupos.")
        
        # Convertir colores hex a RGB para asignar a los puntos
        colores_rgb_clusters = []
        for color_hex in self.colores_clusters:
            # Convertir hex a RGB (asumiendo formato #RRGGBB)
            color_hex = color_hex.lstrip('#')
            rgb = tuple(int(color_hex[i:i+2], 16) for i in (0, 2, 4))
            colores_rgb_clusters.append(rgb)
        
        # Crear puntos con colores de cluster asignados
        puntos_coloreados = []
        for i, punto_original in enumerate(puntos_originales):
            cluster_asignado = self.grupos_finales[i]
            color_cluster = colores_rgb_clusters[cluster_asignado]
            
            # Crear nuevo punto con el color del cluster
            punto_coloreado = PuntoImagen(
                coordenadas=punto_original.coordenadas,
                color_RGB=punto_original.color_RGB,
                color_visualizacion=color_cluster,
                etiqueta=f"Cluster_{cluster_asignado}"
            )
            puntos_coloreados.append(punto_coloreado)
        
        # Crear centroides con sus colores correspondientes
        centroides_coloreados = []
        for i, centroide in enumerate(self.centroides_finales):
            color_cluster = colores_rgb_clusters[i]
            
            centroide_coloreado = PuntoImagen(
                coordenadas=centroide.coordenadas,
                color_RGB=centroide.color_RGB,
                color_visualizacion=color_cluster,
                etiqueta=f"Centroide_{i}"
            )
            centroides_coloreados.append(centroide_coloreado)
        
        return {
            'puntos': puntos_coloreados,
            'centroides': centroides_coloreados
        }


class AlgoritmoKMeans:
    """
    Implementación OPTIMIZADA del algoritmo K-means para agrupamiento por color.
    
    Esta versión calcula distancias on-the-fly en lugar de precomputar una matriz
    completa, permitiendo procesar imágenes de cualquier tamaño.
    """
    
    def __init__(self, datos: Imagen | List[PuntoImagen]):
        """
        Inicializa el algoritmo K-means.
        
        Args:
            datos: Instancia de Imagen o lista de PuntoImagen
        """
        if not isinstance(datos, Imagen) and not isinstance(datos, list):
            raise ValueError('No se mandan los datos correctos, se espera Imagen o lista')
        
        self.imagen = datos if isinstance(datos, Imagen) else None
        self.puntos: List[PuntoImagen] = datos if isinstance(datos, list) else []
        self.resultados: Optional[ResultadosKMeans] = None
    
    @staticmethod
    def calcular_distancia_color(punto1: PuntoImagen, punto2: PuntoImagen) -> float:
        """
        Calcula la distancia euclidiana entre los colores RGB de dos puntos.
        
        Args:
            punto1: Primer punto
            punto2: Segundo punto
            
        Returns:
            Distancia euclidiana entre colores RGB
        """
        return np.linalg.norm(punto1.color_RGB - punto2.color_RGB)
    
    def generar_puntos_aleatorios(self, n: int) -> List[PuntoImagen]:
        """
        Genera n puntos aleatorios como PuntoImagen en la imagen.
        
        Args:
            n: Número de puntos a generar
            
        Returns:
            Lista de PuntoImagen con coordenadas aleatorias y colores de la imagen
        """
        if not self.imagen.seleccionada:
            raise ValueError("No hay imagen seleccionada")
        
        puntos = []
        for i in range(n):
            # Coordenadas aleatorias dentro de la imagen
            x = random.randint(0, self.imagen.ancho - 1)
            y = random.randint(0, self.imagen.alto - 1)
            
            # Color RGB del píxel
            color_rgb = self.imagen.obtener_color_pixel((x, y))
            
            punto = PuntoImagen(
                coordenadas=[x, y],
                color_RGB=color_rgb,
                etiqueta=f"P{i+1}"
            )
            puntos.append(punto)
        
        self.puntos = puntos
        return puntos
    
    def _inicializar_centroides_aleatorio(self, k: int) -> List[PuntoImagen]:
        """
        Inicializa k centroides de forma aleatoria simple.
        Más rápido que K-means++ para conjuntos de datos muy grandes.
        """
        if k > len(self.puntos):
            raise ValueError(f"k ({k}) no puede ser mayor que el número de puntos ({len(self.puntos)})")
        
        # Seleccionar k puntos aleatorios como centroides iniciales
        indices_aleatorios = random.sample(range(len(self.puntos)), k)
        centroides = [self.puntos[i] for i in indices_aleatorios]
        
        return centroides
    
    def _inicializar_centroides_kmeans_plus_plus(self, k: int, max_muestras: int = 10000) -> List[PuntoImagen]:
        """
        Inicializa k centroides usando K-means++ con muestreo para eficiencia.
        
        Args:
            k: Número de centroides
            max_muestras: Máximo número de puntos a considerar para eficiencia
        """
        if k > len(self.puntos):
            raise ValueError(f"k ({k}) no puede ser mayor que el número de puntos ({len(self.puntos)})")
        
        # Si hay muchos puntos, trabajar con una muestra para eficiencia
        if len(self.puntos) > max_muestras:
            indices_muestra = random.sample(range(len(self.puntos)), max_muestras)
            puntos_muestra = [self.puntos[i] for i in indices_muestra]
            print(f"Usando muestra de {len(puntos_muestra)} puntos para K-means++")
        else:
            puntos_muestra = self.puntos
            indices_muestra = list(range(len(self.puntos)))
        
        centroides = []
        
        # Primer centroide aleatorio
        primer_indice = random.randint(0, len(puntos_muestra) - 1)
        centroides.append(puntos_muestra[primer_indice])
        
        # Resto de centroides usando K-means++
        for _ in range(1, k):
            # Calcular distancia mínima de cada punto a los centroides existentes
            distancias_minimas = []
            
            for punto in puntos_muestra:
                min_dist = float('inf')
                for centroide in centroides:
                    dist = self.calcular_distancia_color(punto, centroide)
                    min_dist = min(min_dist, dist)
                distancias_minimas.append(min_dist)
            
            # Convertir distancias a probabilidades
            distancias_array = np.array(distancias_minimas)
            if np.sum(distancias_array) > 0:
                probabilidades = distancias_array / np.sum(distancias_array)
            else:
                probabilidades = np.ones(len(puntos_muestra)) / len(puntos_muestra)
            
            # Elegir siguiente centroide con probabilidad proporcional a la distancia
            siguiente_indice = np.random.choice(len(puntos_muestra), p=probabilidades)
            centroides.append(puntos_muestra[siguiente_indice])
        
        return centroides
    
    def _asignar_puntos_a_clusters(self, centroides: List[PuntoImagen]) -> np.ndarray:
        """
        Asigna cada punto al centroide más cercano basándose en color RGB.
        
        Returns:
            Array con la asignación de cada punto a un cluster (0 a k-1)
        """
        n_puntos = len(self.puntos)
        grupos = np.zeros(n_puntos, dtype=int)
        
        # Mostrar progreso para conjuntos grandes
        if n_puntos > 50000:
            print("Asignando puntos a clusters...")
            paso_progreso = n_puntos // 10
        
        for i, punto in enumerate(self.puntos):
            min_distancia = float('inf')
            mejor_cluster = 0
            
            for j, centroide in enumerate(centroides):
                distancia = self.calcular_distancia_color(punto, centroide)
                
                if distancia < min_distancia:
                    min_distancia = distancia
                    mejor_cluster = j
            
            grupos[i] = mejor_cluster
            
            # Mostrar progreso
            if n_puntos > 50000 and i % paso_progreso == 0:
                progreso = (i / n_puntos) * 100
                print(f"\r  Progreso: {progreso:.0f}%{' ' * 5}", end='')
        
        return grupos
    
    def _calcular_nuevos_centroides(self, grupos: np.ndarray, k: int) -> List[PuntoImagen]:
        """
        Calcula nuevos centroides como el promedio de colores RGB de cada cluster.
        
        Args:
            grupos: Asignación actual de puntos a clusters
            k: Número de clusters
            
        Returns:
            Lista de nuevos centroides
        """
        nuevos_centroides = []
        
        for cluster_id in range(k):
            # Obtener puntos del cluster
            indices_cluster = np.where(grupos == cluster_id)[0]
            
            if len(indices_cluster) == 0:
                # Cluster vacío: elegir punto aleatorio
                punto_aleatorio = random.choice(self.puntos)
                nuevos_centroides.append(punto_aleatorio)
                print(f"  Advertencia: Cluster {cluster_id} vacío, asignando punto aleatorio")
                continue
            
            # Calcular promedio de colores RGB
            puntos_cluster = [self.puntos[i] for i in indices_cluster]
            colores_rgb = np.array([p.color_RGB for p in puntos_cluster])
            color_promedio = np.mean(colores_rgb, axis=0)
            
            # Calcular coordenadas promedio también
            coordenadas = np.array([p.coordenadas for p in puntos_cluster])
            coord_promedio = np.mean(coordenadas, axis=0)
            
            # Crear nuevo centroide con valores promedio
            nuevo_centroide = PuntoImagen(
                coordenadas=coord_promedio,
                color_RGB=color_promedio,
                etiqueta=f"Centroide_{cluster_id}"
            )
            
            nuevos_centroides.append(nuevo_centroide)
        
        return nuevos_centroides
    
    @cronometro
    def ejecutar(self, k: int, max_iteraciones: int = 100, 
                 tolerancia: float = 1e-4, usar_kmeans_plus_plus: bool = True) -> ResultadosKMeans:
        """
        Ejecuta el algoritmo K-means optimizado.
        
        Args:
            k: Número de clusters
            max_iteraciones: Número máximo de iteraciones
            tolerancia: Cambio mínimo en centroides para continuar
            usar_kmeans_plus_plus: Si usar K-means++ para inicialización (más lento pero mejor)
            
        Returns:
            ResultadosKMeans con el historial completo y resultados finales
        """
        if not self.puntos:
            raise ValueError("No hay puntos para procesar.")
        
        print(f"\n🎯 Ejecutando K-means optimizado con k={k}")
        print(f"📊 Número de puntos: {len(self.puntos):,}")
        print(f"⚙️  Configuración: max_iter={max_iteraciones}, tolerancia={tolerancia}")
        
        # Inicializar resultados
        self.resultados = ResultadosKMeans(k)
        
        # Inicializar centroides
        if usar_kmeans_plus_plus and len(self.puntos) <= 100000:
            print("🎲 Inicializando centroides con K-means++...")
            centroides = self._inicializar_centroides_kmeans_plus_plus(k)
        else:
            print("🎲 Inicializando centroides aleatoriamente...")
            centroides = self._inicializar_centroides_aleatorio(k)
        
        # Estado inicial
        print("📍 Calculando asignaciones iniciales...")
        grupos = self._asignar_puntos_a_clusters(centroides)
        self.resultados.agregar_iteracion(centroides, grupos)
        
        # Iteraciones del algoritmo
        convergio = False
        iteracion = 0
        
        print(f"\n🔄 Iniciando iteraciones K-means...")
        
        while iteracion < max_iteraciones and not convergio:
            iteracion += 1
            print(f"\n--- Iteración {iteracion}/{max_iteraciones} ---")
            
            # Guardar centroides anteriores para verificar convergencia
            centroides_anteriores = centroides.copy()
            
            # Paso 1: Recalcular centroides
            print("🧮 Recalculando centroides...")
            centroides = self._calcular_nuevos_centroides(grupos, k)
            
            # Paso 2: Reasignar puntos
            print("📍 Reasignando puntos a clusters...")
            grupos = self._asignar_puntos_a_clusters(centroides)
            
            # Guardar iteración
            self.resultados.agregar_iteracion(centroides, grupos)
            
            # Verificar convergencia
            cambio_total = 0
            print(f"📏 Verificando convergencia:")

            for i in range(k):
                if i < len(centroides_anteriores):
                    cambio = self.calcular_distancia_color(centroides[i], centroides_anteriores[i])
                    cambio_total += cambio
                    
                    print(f"  Centroide {i+1}: cambio={cambio:.4f}")
                    print(f"    RGB: {centroides[i].color_RGB.astype(int)} (antes: {centroides_anteriores[i].color_RGB.astype(int)})")

            print(f"  💡 Cambio total: {cambio_total:.4f} (tolerancia: {tolerancia})")

            if cambio_total < tolerancia:
                convergio = True
                print(f"  ✅ ¡Convergencia alcanzada en iteración {iteracion}!")
            else:
                print(f"  ⏭️  Continuando (cambio > tolerancia)...")
        
        if not convergio:
            print(f"  ⏰ Máximo de iteraciones alcanzado ({max_iteraciones})")
        
        # Finalizar
        self.resultados.finalizar(centroides, grupos)
        
        # Mostrar estadísticas finales
        stats = self.resultados.obtener_estadisticas()
        print(f"\n🎉 K-means completado:")
        print(f"📈 Iteraciones ejecutadas: {stats['iteraciones']}")
        print(f"🎯 Clusters formados: {stats['k']}")
        print(f"📊 Distribución de puntos:")
        
        for i, info in stats['clusters'].items():
            print(f"  🟦 Cluster {i+1}: {info['puntos']:,} puntos ({info['porcentaje']}%) - "
                  f"RGB: {info['color_rgb']}")
        
        return self.resultados