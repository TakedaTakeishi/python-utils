
from collections import deque
from dataclasses import dataclass
from typing import List
import time
from colorama import init, Cursor
from utils.funciones_estandar_V2_1 import try_except

@dataclass
class Estado:
    nombre: str
    # "0": {"estado": "q1", "escribir": "X", "mover": "D"}
    trancisiones: dict[str, dict[str, str]]  # Clave: símbolo de entrada, valor: dict con estado, escribir y mover  

class MaquinaEstados:
    def __init__(self, estados: List[Estado], estado_inicial: str, estados_aceptacion: List[str] = None):
        """
        Inicializa la máquina de estados.

        Args:
            estados (List[Estado]): Lista de estados de la máquina.
            estado_inicial (str): Nombre del estado inicial.
            estados_aceptacion (List[str], optional): Lista de estados de aceptación. Por defecto es None.
        """
        self.estados = {estado.nombre: estado for estado in estados}
        self.estado_inicial = estado_inicial
        self.estado_actual = estado_inicial
        self.estados_aceptacion = estados_aceptacion if estados_aceptacion is not None else []

    def transicion(self, simbolo: str) -> dict[str, str] | bool:
        """
        Realiza una transición en la máquina de estados.

        Args:
            simbolo (str): Símbolo de entrada para la transición.

        Returns:
            dict[str, str] or bool: diccionario con el estado actual, el símbolo a escribir y el movimiento que hacer
                                    o false si no se pudo realizar
        """
        if self.estado_actual in self.estados:
            estado = self.estados[self.estado_actual]
            if simbolo in estado.trancisiones:
                transicion = estado.trancisiones[simbolo]
                self.estado_actual = transicion["estado"]
                return transicion
            else:
                print(f"\nTerminado en el estado '{self.estado_actual}'.")
                return False

        else:
            raise ValueError(f"Estado actual '{self.estado_actual}' no encontrado en la máquina de estados.")
        
    def reiniciar(self) -> None:
        """Reinicia la máquina de estados a su posición inicial"""
        self.estado_actual = self.estado_inicial
        
class MaquinaTuring:
    def __init__(
            self,
            descripcion: str,
            automata: MaquinaEstados,
            alfabeto_cinta: List[str],
            alfabeto_entrada: List[str],
            posicion_cabezal: int = 0,
            tiempo_refresco: float = 0.15, # Decisegundo entre refrescos de pantalla
    ):
        """
        Inicializa la máquina de Turing.

        Args:
            automata (MaquinaEstados): Máquina de estados que define las transiciones.
            alfabeto_cinta (List[str]): Alfabeto de la cinta.
            alfabeto_entrada (List[str]): Alfabeto de entrada.
            posicion_cabezal (int, optional): Posición del cabezal en la cinta. Por defecto es 0.
            tiempo_refresco (int, optional): Tiempo entre refrescos de pantalla en decasegundos. Por defecto es 1.
        """
        self.descripcion = descripcion
        self.automata = automata
        self.alfabeto_cinta = alfabeto_cinta
        self.alfabeto_entrada = alfabeto_entrada
        self.posicion_cabezal = posicion_cabezal
        self.tiempo_refresco = tiempo_refresco
        self.cinta = deque([' '])
        self.historial: List[dict[str, str]] = None # Para impresion

    def cargar_cadena(self, cadena: str) -> bool:
        """
        Carga una cadena en la cinta.

        Args:
            cadena (str): Cadena a cargar en la cinta.
        """
        if not all(caracter in self.alfabeto_entrada for caracter in cadena):
            print("La cadena contiene caracteres no válidos para el alfabeto de entrada.")
            return False
        
        self.cinta = deque(cadena)
        self.posicion_cabezal = 0
        self.automata.reiniciar()
        self.historial = []
        return True
    
    def _actualizar_caracter_cinta(self, caracter: str, simbolo_actual: str):
        if caracter not in self.alfabeto_cinta:
            raise ValueError(f"El símbolo '{caracter}' no está en el alfabeto de la cinta.")
        
        if simbolo_actual != caracter:
            # Si el símbolo a escribir es el mismo que el actual, no se modifica la cinta
            self.cinta[self.posicion_cabezal] = caracter
    
    def _actualizar_indice_cabezal(self, direccion: str):
        """
        Actualiza la posición del cabezal en la cinta según la dirección indicada.

        Args:
            direccion (str): Dirección a mover el cabezal ('D' para derecha, 'I' para izquierda).

        raises:
            IndexError: Si el cabezal se mueve fuera de los límites de la cinta.
        """
        if direccion == 'D':
            self.posicion_cabezal += 1
            if self.posicion_cabezal >= len(self.cinta):
                self.cinta.append(' ')  # Agrega un espacio en blanco si el cabezal se mueve fuera de los límites
        elif direccion == 'I':
            if self.posicion_cabezal == 0:
                self.cinta.appendleft(' ')  # Agrega un espacio en blanco al inicio si el cabezal se desea moverse fuera de los límites
            else:
                self.posicion_cabezal -= 1
        else:
            raise ValueError(f"Dirección '{direccion}' no válida. Debe ser 'D' (derecha) o 'I' (izquierda).")
                
    
    def _actualizar_cinta(self) -> bool:
        """
        Actualiza la cinta según la transición actual del autómata.

        raises:
            ValueError: Si el símbolo a escribir no está en el alfabeto de la cinta.

        returns:
            bool: indica si hay trancisión o no, para poder terminar la ejecución.
        """
        # Se realiza el cambio
        simbolo_actual = self.cinta[self.posicion_cabezal]
        transicion = self.automata.transicion(simbolo_actual)
        
        if transicion:
            self._actualizar_caracter_cinta(transicion["escribir"], simbolo_actual)
            self.historial.append({
                "posicion_cabezal": self.posicion_cabezal,
                "cinta": ''.join(self.cinta),
                "estado": self.automata.estado_actual
            })

            self._actualizar_indice_cabezal(transicion["mover"])
            self.historial.append({
                "posicion_cabezal": self.posicion_cabezal,
                "cinta": ''.join(self.cinta),
                "estado": self.automata.estado_actual
            })
            return True
        else:
            return False


    def ejecutar(self):
        """
        Ejecuta la máquina de Turing hasta que alcance un estado de aceptación o no haya más transiciones.

        raises:
            ValueError: Si el símbolo a escribir no está en el alfabeto permitido.
        """
        
        # Guardamos el estado inicial
        self.historial.append({
            "estado": self.automata.estado_actual,
            "posicion_cabezal": self.posicion_cabezal,
            "cinta": ''.join(self.cinta)
        })
        
        while True:
            if self.posicion_cabezal < 0 or self.posicion_cabezal >= len(self.cinta):
                print('Posición del cabezal: ', self.posicion_cabezal)
                raise IndexError("El cabezal está fuera de los límites de la cinta.")
            
            # Actualizar la cinta hasta que no pueda hacer más transiciones.
            if not self._actualizar_cinta():
                break

    def imprimir_movimientos(self, tiempo: float = None):
        """
        Versión alternativa usando técnicas más robustas para evitar parpadeo
        """
        tiempo_refresco = tiempo if tiempo else self.tiempo_refresco

        if self.historial is None:
            print("No se ha ejecutado la máquina de Turing. Ejecuta el método 'ejecutar()' primero.")
            return
        
        try:
            init()  # Inicializa colorama
            
            #print("< Movimientos de la máquina de Turing >")
            
            # Reservar espacio para las 3 líneas
            print()  # Línea del estado
            print()  # Línea del cabezal  
            print()  # Línea de la cinta
            print()  # Línea extra para el movimiento del cursor
            
            for i, movimiento in enumerate(self.historial):
                # Subir a la posición inicial
                print(Cursor.UP(4), end='')
                
                posicion_cabezal = movimiento["posicion_cabezal"]
                estado = movimiento['estado']
                cinta = movimiento["cinta"]
                
                # Crear las líneas con padding para evitar caracteres residuales
                max_width = max(len(cinta), posicion_cabezal + len(estado) + 5)
                
                linea_estado = (' ' * posicion_cabezal + estado).ljust(max_width)
                linea_cabezal = (' ' * posicion_cabezal + 'v').ljust(max_width)
                linea_cinta = cinta.ljust(max_width)
                
                # Imprimir con limpieza completa
                print(f'\r{linea_estado}\n{linea_cabezal}\n{linea_cinta}\n')
                time.sleep(tiempo_refresco)

            # Resultado final
            if self.automata.estados_aceptacion:
                ultimo_movimiento = self.historial[-1]
                estado_final = ultimo_movimiento['estado']
                if estado_final in self.automata.estados_aceptacion:
                    print(f'✓ Cadena aceptada')
                else:
                    print('✗ Cadena no aceptada')

        except KeyboardInterrupt:
            print("\nEjecución interrumpida por el usuario.")
            return

    def imprimir_movimientos_1(self, tiempo = None):
        """
        Imprime el historial de movimientos de la máquina de Turing. 
        Versión corregida que evita el parpadeo del cursor.
        
        Args:
            tiempo: en segundos (o decimas de segundo) para el refresco de la pantalla
        """
        tiempo_refresco = tiempo if tiempo else self.tiempo_refresco
        if self.historial is None:
            print("No se ha ejecutado la máquina de Turing. Ejecuta el método 'ejecutar()' primero.")
            return
        
        try:
            primer_estado = self.historial[0]['estado']
            init()  # Inicializa colorama

            #print("< Movimientos de la máquina de Turing >")
            
            # Imprimir estado inicial
            print(primer_estado)
            print('v')  # Cabezal inicial
            print('')   # Cinta inicial (vacía)

            for movimiento in self.historial:
                # Subir 3 líneas
                print(Cursor.UP(3), end='')
                
                posicion_cabezal = movimiento["posicion_cabezal"]
                estado = movimiento['estado']
                cinta = movimiento["cinta"]

                # CLAVE: Limpiar cada línea antes de escribir
                # Línea 1: Estado (limpiar y escribir)
                print('\033[2K', end='')  # Limpiar línea completa
                print(' ' * posicion_cabezal + estado)

                # Línea 2: Cabezal (limpiar y escribir)
                print('\033[2K', end='')  # Limpiar línea completa
                print(' ' * posicion_cabezal + 'v')

                # Línea 3: Cinta (limpiar y escribir)
                print('\033[2K', end='')  # Limpiar línea completa
                print(cinta)

                time.sleep(tiempo_refresco)

            # Resultado final
            if self.automata.estados_aceptacion:
                ultimo_movimiento = self.historial[-1]
                estado_final = ultimo_movimiento['estado']
                if estado_final in self.automata.estados_aceptacion:
                    print('\n✓ Cadena aceptada')
                else:
                    print('\n✗ Cadena no aceptada')

        except KeyboardInterrupt:
            print("\nEjecución interrumpida por el usuario.")
            return
        
    def actualizar_tiempo_refresco(self, tiempo: float):
        """Actualiza el tiempo en el que se actualiza cada paso de la ejecución de la máquina de turing"""
        if tiempo <= 0.09:
            print('Valores demasiado rápidos como para poder mostrar los datos correctamente')
            return
        
        self.tiempo_refresco = tiempo
    

    def __str__(self):
        """
            Cargando autómata de pila: a_2n_b_n.json
            Autómata de pila 'Autómata {a^2n b^n | n≥0} - Por cada dos 'a's, una 'b'' cargado exitosamente.
            Estados: ["q0", "q1", "q2", "qf"]
            Alfabeto: ['a', 'b']
            Alfabeto de pila: ['X', 'Z']
            Estado inicial: q0
            Símbolo inicial de pila: Z
            Estados de aceptación: ["qf"]
        """
        tam_descripcion = max(len(self.descripcion), len('Maquina de Turing:') + 2)
        texto = [
            '\n*' + '< Maquina de Turing: >'.center(tam_descripcion, '-') + '*',
            f'{self.descripcion}',
            f'* Alfabeto de cinta: {self.alfabeto_cinta}',
            f'* Alfabeto de entrada: {self.alfabeto_entrada}',
            f'* Estados: {list(self.automata.estados.keys())}',
            f'* Estado inicial: {self.automata.estado_inicial}',
            f'* Estados de aceptación: {self.automata.estados_aceptacion}'
        ]
        cadena = '\n'.join(texto)
        return cadena
        

@try_except
def construir_maquina(datos: dict[str, any]) -> MaquinaTuring:
    """
    Constructor de máquinas de turing.
    
    Args:
        datos: Diccionario con todos los datos necesarios para construir una máquina de turing
    """
    if datos is None:
        raise ValueError('No hay datos para construir la máquina de turing')
    
    # 1. Construir los estados
    lista_nombres_estados = datos['estados']
    
    estados = []
    for nombre in lista_nombres_estados:
        transiciones = datos['transiciones'][nombre]
        nuevo_estado = Estado(nombre, transiciones)
        estados.append(nuevo_estado)

    # 2. Construir la máquina de estados
    automata = MaquinaEstados(estados, datos['estado_inicial'], datos['estados_aceptacion'])

    # 3. Construir la máquina de turing
    return MaquinaTuring(datos['descripcion'], automata, datos['alfabeto_de_cinta'], datos['alfabeto'])
    
