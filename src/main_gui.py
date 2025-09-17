# src/main_gui.py
"""
Punto de entrada principal para la aplicación GUI de MiniSIGA
"""
import sys
import os

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.views.main_view import MainView
from src.controllers.main_controller import MainController

def main():
    """Función principal de la aplicación GUI"""
    try:
        print("Iniciando MiniSIGA - Interfaz Gráfica...")
        
        # Crear controlador
        controller = MainController()
        
        # Crear vista principal
        main_view = MainView()
        
        # Conectar vista y controlador
        main_view.set_controller(controller)
        
        # Cargar datos iniciales en todas las vistas
        main_view.refresh_all_views()
        
        print("Sistema iniciado correctamente")
        
        # Ejecutar aplicación
        main_view.run()
        
    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()