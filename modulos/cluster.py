"""
Clase Cluster según especificaciones del módulo base.
"""

from typing import List, Optional, Union
import numpy as np
from .punto import Punto


class Cluster:
    """
    Representa un grupo de puntos en un espacio multidimensional.
    
    Atributos:
        puntos: Una colección de objetos Punto asociados a este cluster.
        nombre: Un identificador de tipo string para el cluster.
        centroide: (Opcional) Un objeto Punto que representa el centroide del cluster.
    """
    
    def __init__(self, 
                 puntos: Optional[List[Punto]] = None, 
                 nombre: str = "Cluster sin nombre",
                 centroide: Optional[Punto] = None):
        """
        Inicializa un cluster.
        
        Args:
            puntos: Lista inicial de puntos del cluster
            nombre: Nombre identificador del cluster
            centroide: Centroide opcional del cluster
        """
        self.puntos = puntos if puntos is not None else []
        self.nombre = nombre
        self.centroide = centroide
    
    def agregar_punto(self, punto: Punto):
        """Agrega un punto al cluster."""
        self.puntos.append(punto)
    
    def eliminar_punto(self, punto: Punto):
        """Elimina un punto del cluster si existe."""
        if punto in self.puntos:
            self.puntos.remove(punto)
    
    def calcular_centroide(self) -> Optional[Punto]:
        """
        Calcula y actualiza el centroide del cluster.
        
        Returns:
            El nuevo centroide o None si no hay puntos
        """
        if not self.puntos:
            self.centroide = None
            return None
        
        # Calcular coordenadas promedio
        x_promedio = sum(p.x for p in self.puntos) / len(self.puntos)
        y_promedio = sum(p.y for p in self.puntos) / len(self.puntos)
        
        # Calcular color promedio
        r_promedio = sum(p.color_rgb[0] for p in self.puntos) / len(self.puntos)
        g_promedio = sum(p.color_rgb[1] for p in self.puntos) / len(self.puntos)
        b_promedio = sum(p.color_rgb[2] for p in self.puntos) / len(self.puntos)
        
        self.centroide = Punto(
            coordenadas=(int(x_promedio), int(y_promedio)),
            color_rgb=(int(r_promedio), int(g_promedio), int(b_promedio))
        )
        
        return self.centroide
    
    def obtener_distancia_a_cluster(self, 
                                   otro: Union['Cluster', Punto], 
                                   metrica: str = 'euclidiana') -> float:
        """
        Calcula y retorna la distancia entre este cluster y otro cluster o punto.
        Usa la distancia al punto más cercano como representante de su clase.
        
        Args:
            otro: Otro cluster o punto
            metrica: Tipo de métrica a usar ('euclidiana' por defecto)
            
        Returns:
            Distancia mínima entre los elementos de los clusters
        """
        if not self.puntos:
            return float('inf')
        
        # Si es un punto individual
        if isinstance(otro, Punto):
            return min(self._distancia_entre_puntos(p, otro, metrica) 
                      for p in self.puntos)
        
        # Si es otro cluster
        if isinstance(otro, Cluster):
            if not otro.puntos:
                return float('inf')
            
            distancia_minima = float('inf')
            for p1 in self.puntos:
                for p2 in otro.puntos:
                    dist = self._distancia_entre_puntos(p1, p2, metrica)
                    distancia_minima = min(distancia_minima, dist)
            
            return distancia_minima
        
        raise TypeError("El argumento debe ser un Cluster o un Punto")
    
    def _distancia_entre_puntos(self, p1: Punto, p2: Punto, metrica: str) -> float:
        """Calcula la distancia entre dos puntos según la métrica especificada."""
        if metrica == 'euclidiana':
            return np.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)
        elif metrica == 'manhattan':
            return abs(p1.x - p2.x) + abs(p1.y - p2.y)
        elif metrica == 'color_rgb':
            # Distancia euclidiana en espacio RGB
            dr = p1.color_rgb[0] - p2.color_rgb[0]
            dg = p1.color_rgb[1] - p2.color_rgb[1]
            db = p1.color_rgb[2] - p2.color_rgb[2]
            return np.sqrt(dr**2 + dg**2 + db**2)
        else:
            raise ValueError(f"Métrica '{metrica}' no soportada")
    
    def __len__(self):
        """Retorna el número de puntos en el cluster."""
        return len(self.puntos)
    
    def __repr__(self):
        """Representación en string del cluster."""
        return f"Cluster(nombre='{self.nombre}', puntos={len(self.puntos)}, centroide={self.centroide is not None})"