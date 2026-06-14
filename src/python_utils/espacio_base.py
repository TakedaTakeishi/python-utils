from abc import ABC, abstractmethod
from typing import List, Optional, Any, Tuple
import numpy as np
from datos.punto import Punto
from datos.cluster import Cluster
from clasificadores.base import Clasificador

class EspacioEuclidiano(ABC):
    """Clase base para todos los espacios euclidianos."""
    
    def __init__(self, clasificador: Clasificador):
        """
        Inicializa un espacio euclidiano.
        
        Args:
            clasificador: Clasificador a utilizar para la clasificación de puntos
        """
        self._clasificador = clasificador
        self._puntos: List[Punto] = []
        self._clusters: List[Cluster] = []
    
    def _borrar_clusters(self) -> None:
        """Elimina todos los clusters del espacio."""
        self._clusters = []
    
    def actualizar_clasificador(self, clasificador: Clasificador) -> None:
        """
        Actualiza el clasificador del espacio.
        
        Args:
            clasificador: Nuevo clasificador a utilizar
        """
        self._clasificador = clasificador
    
    def ingresar_punto(self, coordenadas: List[float]) -> None:
        """
        Ingresa un nuevo punto al espacio (sin clasificarlo).
        
        Args:
            coordenadas: Lista de coordenadas del punto
        """
        self._puntos.append(Punto(coordenadas))
    
    def clasificar_punto(self, punto: Punto, agregar_al_cluster: bool = True) -> Optional[Cluster]:
        """
        Clasifica un punto utilizando el clasificador actual.
        
        Args:
            punto: Punto a clasificar
            agregar_al_cluster: Si es True, agrega el punto al cluster asignado
            
        Returns:
            Cluster al que ha sido asignado el punto, o None si no pudo clasificarse
        """
        self._clasificador.ingresar_datos(self._clusters, punto)
        self._clasificador.clasificacion(agregar_al_cluster)
        return self._clasificador.pertenencia
    
    @abstractmethod
    def crear_cluster(self, n_puntos: int, centro: Tuple[float, ...], 
                     dispersion: Tuple[float, ...], etiqueta: str, cluster: Cluster) -> None:
        """
        Crea un nuevo cluster en el espacio.
        
        Args:
            n_puntos: Número de puntos a generar para el cluster
            centro: Coordenadas del centro del cluster
            dispersion: Valores de dispersión para cada dimensión
            etiqueta: Identificador del cluster
        """
        pass
    
    @abstractmethod
    def dibujar(self, punto_nuevo: Optional[Punto] = None, 
               mostrar_distancias: bool = False, **kwargs: Any) -> None:
        """
        Visualiza el espacio con todos sus clusters y, opcionalmente, un punto adicional.
        
        Args:
            punto_nuevo: Punto adicional a destacar en la visualización
            mostrar_distancias: Si es True, muestra las distancias a los centroides
            **kwargs: Parámetros adicionales para la visualización
        """
        pass