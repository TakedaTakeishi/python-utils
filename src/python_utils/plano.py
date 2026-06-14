import numpy as np
from typing import List, Optional, Tuple, Any
from datos.punto import Punto
from datos.cluster import Cluster
from clasificadores.base import Clasificador
from visualizacion.visualizador_base import Visualizador
from .espacio_base import EspacioEuclidiano

class Plano(EspacioEuclidiano):
    """Implementación de un espacio euclidiano bidimensional (plano)."""
    
    def __init__(self, clasificador: Clasificador, visualizador: Optional[Visualizador] = None):
        """
        Inicializa un plano 2D.
        
        Args:
            clasificador: Clasificador a utilizar
            visualizador: Visualizador a utilizar (opcional)
        """
        super().__init__(clasificador)
        self._visualizador = visualizador
    
    def crear_cluster(self, n_puntos: int, centro: Tuple[float, float], 
                      dispersion: Tuple[float, float], etiqueta: str) -> None:
        """
        Crea un nuevo cluster en el plano.
        
        Args:
            n_puntos: Número de puntos a generar
            centro: Coordenadas (x, y) del centro
            dispersion: Valores de dispersión (dx, dy)
            etiqueta: Identificador del cluster
        """
        # Generar puntos con distribución normal alrededor del centro
        x = np.random.normal(centro[0], dispersion[0], n_puntos)
        y = np.random.normal(centro[1], dispersion[1], n_puntos)
        
        # Crear puntos y agregarlos al cluster
        puntos = [Punto((x[i], y[i])) for i in range(n_puntos)]
        cluster = Cluster(etiqueta, puntos)
        self._clusters.append(cluster)
    
    def dibujar(self, punto_nuevo: Optional[Punto] = None, 
                mostrar_distancias: bool = False, **kwargs: Any) -> None:
        """
        Visualiza el plano, sus clusters y opcionalmente un punto adicional.
        
        Args:
            punto_nuevo: Punto adicional a destacar
            mostrar_distancias: Si es True, muestra distancias a centroides
            **kwargs: Parámetros adicionales para la visualización
        """
        if self._visualizador:
            # Usar el visualizador configurado
            self._visualizador.dibujar(
                self._clusters, 
                punto_nuevo, 
                self._clasificador.distancias if mostrar_distancias else None, 
                pertenencia=self._clasificador.pertenencia,
                punto_clasificado=self._clasificador.punto_actual(),
                **kwargs
            )
        else:
            # Si no hay visualizador, usar visualización por defecto de matplotlib
            from visualizacion.visualizador_matplotlib import VisualizadorMatplotlib
            visualizador = VisualizadorMatplotlib()
            visualizador.dibujar(
                self._clusters, 
                punto_nuevo, 
                self._clasificador.distancias if mostrar_distancias else None, 
                pertenencia=self._clasificador.pertenencia,
                punto_clasificado=self._clasificador.punto_actual(),
                **kwargs
            )