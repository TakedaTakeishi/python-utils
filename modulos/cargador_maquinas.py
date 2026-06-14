""" 
Módulo que carga autómatas desde una carpeta específica (por defecto 'maquinas').
Devuelve una lista de autómatas cargados desde archivos JSON.
"""
import json
from typing import List, Dict, Any
#from utils.funciones_estandar_V2 import try_except, input_validado, eleccion
from pathlib import Path
from modules.maquina_turing import MaquinaEstados, MaquinaTuring, Estado, construir_maquina

class ModuloCargadorMaquinas:
    """ Recupera autómatas desde archivos JSON en una carpeta específica. """
    
    def __init__(self, ruta: str = None):
        """
        Inicializa el cargador de autómatas.
        
        Args:
            ruta (str, optional): Ruta personalizada para cargar los autómatas.
                                Si es None, busca la carpeta 'maquinas' en el directorio padre.
        """
        if ruta is None:
            # Ruta por defecto a la carpeta 'maquinas' en el directorio padre
            directorio_padre = Path.cwd()
            self.ruta = directorio_padre / "maquinas"
        else:
            self.ruta = Path(ruta)
        
        # Validaciones
        if not self.ruta.exists():
            raise FileNotFoundError(f"La ruta '{self.ruta}' no existe.")
        if not self.ruta.is_dir():
            raise NotADirectoryError(f"La ruta '{self.ruta}' no es un directorio.")
        
        print(f"Carpeta de autómatas encontrada: {self.ruta}")

    def cargar_maquinas(self) -> List[MaquinaTuring]:
        """
        Carga las máquinas de Turing desde archivos JSON en la ruta especificada.
        Returns:
            List[MaquinaTuring]: Lista de máquinas de Turing cargadas.
        """
        maquinas_datos = []
        carpeta = self.ruta

        # Recoger todos los archivos .json
        for archivo in carpeta.glob("*.json"):
            with open(archivo, 'r', encoding='utf-8') as f:
                try:
                    datos = json.load(f)
                    maquinas_datos.append(datos)
                except json.JSONDecodeError as e:
                    print(f'Error en el archivo {archivo.name}: {e}')
        
        # Construir las máquinas
        maquinas = []
        for datos in maquinas_datos:
            maquina_turing = construir_maquina(datos)
            maquinas.append(maquina_turing)

        return maquinas
        
    

    