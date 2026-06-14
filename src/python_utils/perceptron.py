import numpy as np
from numpy.typing import NDArray
from typing import Callable, List, Dict, Any
from .utilidades import try_except, input_validado, eleccion
class Clase:
    """
    Clase para representar un conjunto de datos y su correspondiente etiqueta.
    
    Atributos:
        data (NDArray): Datos de entrada.
        label (str): Etiqueta de la clase.
    """
    def __init__(self, data: NDArray, label: str):
        self.data = data
        self.label = label
    
    def pertenece(self, x: NDArray) -> int:
        """
        Determina si un punto pertenece a la clase.
        
        Args:
            x (NDArray): Punto a evaluar
        
        Returns:
            int: 1 si pertenece a la clase, 0 en caso contrario.
        """
        # Asumimos que el último valor de x es el bias
        # Eliminamos el bias de x para que tenga la misma cantidad de columnas que los datos
        x = x[:-1]
        assert x.shape[0] == self.data.shape[1], f"El vector {x} no tiene la misma cantidad de columnas que los datos de la clase {self.label}"
        return True if np.any(np.all(self.data == x, axis=1)) else False

class Perceptron:

    def __init__(self, nombre: str = 'Perceptrón', pesos: NDArray = None, clases: List[Clase] = None, bias: float = 1.0, taza_aprendizaje: float = 0.3, iteraciones_max: int = 50):
        """
        Inicializa el perceptrón con los datos de entrada y la tasa de aprendizaje.
        
        Args:
            pesos (NDArray): Pesos iniciales del perceptrón.
            clases (List[Clase]): Lista de objetos Clase que contienen los datos y etiquetas.
            bias (float): Valor del sesgo (bias).
            taza_aprendizaje (float): Tasa de aprendizaje para la actualización de pesos.
        """
        self.nombre = nombre
        self.bias = bias
        self.pesos_iniciales = pesos
        # Incluimos en los pesos el bias, que se multiplicará por el valor 1
        self.pesos = np.hstack((pesos, bias)) if pesos is not None else None
        self.clases = clases
        self.taza_aprendizaje = taza_aprendizaje
        self.iteraciones = iteraciones_max
        self.vectores = self._vectores_aleatorios()
        self.iteraciones_convergencia = 0
        self.operaciones: List[Dict[str, Any]] = []

    def _vectores_aleatorios(self) -> NDArray:
        """
        Genera un conjunto de vectores aleatorios a partir de las clases.
        
        Args:
            clases (List[Clase]): Lista de objetos Clase que contienen los datos y etiquetas.
        
        Returns:
            NDArray: Matriz de vectores aleatorios.
        """
        vectores = np.concatenate([clase.data for clase in self.clases], axis=0) # Verticalmente
        # Ingresamos el valor que se multiplicará por el bias como última columna
        vectores = np.insert(vectores, vectores.shape[1], 1, axis=1)
        return np.random.permutation(vectores) # Mezclamos los vectores

    @staticmethod
    def _funcion_activacion(x: float) -> int:
        """
        Función de activación escalón del perceptrón.
        
        Args:
            x (float): Valor de entrada.
        
        Returns:
            int: 1 si x >= 0, 0 en caso contrario.
        """
        return 1 if x >= 0 else 0

    @try_except
    def aprendizaje(self):
        """
        Optimiza los pesos del perceptrón utilizando el algoritmo de aprendizaje.
        """
        assert self.pesos is not None, "Los pesos no pueden ser None"
        assert self.clases is not None, "Las clases no pueden ser None"
        # Validamos que se puedan realizar las operaciones
        columnas_pesos = self.pesos.shape[0]
        columnas_vectores = self.vectores.shape[1]
        assert columnas_pesos == columnas_vectores, f"Los pesos ({columnas_pesos}) y los vectores ({columnas_vectores}) no tienen la misma cantidad de columnas"
        
        iteracion = 0    
        while True:
            hay_error = False
            for i in range(self.vectores.shape[0]):
                # Obtenemos el vector de entrada
                vector = self.vectores[i]
                # Calculamos la salida del perceptrón
                clase_predicha = self._funcion_activacion(np.dot(self.pesos, vector))
                # Verficamos si hay error
                clase_real = self._clase_real(vector)
                if clase_real != clase_predicha:
                    # Actualizamos los pesos si hay error
                    self.pesos = self.pesos + self.taza_aprendizaje * (clase_real - clase_predicha) * vector
                    hay_error = True
                
            iteracion += 1

            # Si no hay error o se alcanzó el número máximo de iteraciones, salimos
            if not hay_error or iteracion >= self.iteraciones:
                break

        # Guardamos el número de iteraciones
        self.iteraciones_convergencia = iteracion


    def _clase_real(self, vector: NDArray) -> int:
        """
        Determina la clase real del vector de entrada.
        
        Args:
            vector (NDArray): Vector de entrada.
        
        Returns:
            int: Clase real del vector.
        """
        for indice, clase in enumerate(self.clases):
            if clase.pertenece(vector):
                return indice
        raise ValueError(f"El vector {vector} no pertenece a ninguna clase")           

    def predecir(self, vector: NDArray) -> int:
        """
        Predice la clase de un vector de entrada.
        
        Args:
            vector (NDArray): Vector de entrada.
        
        Returns:
            int: Clase predicha del vector.
        """
        assert self.pesos is not None, "Los pesos no pueden ser None"
        assert self.clases is not None, "Las clases no pueden ser None"
        # Validamos que se puedan realizar las operaciones
        columnas_pesos = self.pesos.shape[0]
        columnas_vector = vector.shape[0]
        assert columnas_pesos == columnas_vector, f"Los pesos ({columnas_pesos}) y el vector ({columnas_vector}) no tienen la misma cantidad de columnas"
        
        # Calculamos la salida del perceptrón
        clase_predicha = self._funcion_activacion(np.dot(self.pesos, vector))
        return clase_predicha     

    def obtener_pesos(self) -> NDArray:
        """
        Devuelve los pesos del perceptrón con el bias.
        
        Returns:
            NDArray: Pesos del perceptrón.
        """
        return self.pesos # Incluye el bias

    def __str__(self) -> str:
        """
        Devuelve una representación en cadena del perceptrón.
        
        Returns:
            str: Representación en cadena del perceptrón
        """
        titulo = f"+---<{self.nombre}>---+\n"
        convergencia = f"Iteraciones de convergencia: {self.iteraciones_convergencia}\n"
        orden_vectores = f"Vectores: \n{self.vectores}\n"
        pesos = f"Pesos finales: {self.pesos}\n"
        return titulo + convergencia + orden_vectores + pesos
        
        

