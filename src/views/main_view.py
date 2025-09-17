# src/views/main_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from src.views.base_view import BaseView
from src.views.dashboard_view import DashboardView
from src.views.estudiantes_view import EstudiantesView
from src.views.cursos_view import CursosView
from src.views.inscripciones_view import InscripcionesView
from src.views.matriculas_view import MatriculasView
from src.views.consultas_view import ConsultasView

class MainView(BaseView):
    """Vista principal del sistema MiniSIGA"""
    
    def __init__(self):
        super().__init__()
        self.window = tk.Tk()
        self.window.title("MiniSIGA - Sistema de Información de Gestión Académica")
        self.window.geometry("1200x800")
        self.center_window(self.window, 1200, 800)
        
        # Variables para las vistas
        self.dashboard_view = None
        self.estudiantes_view = None
        self.cursos_view = None
        self.inscripciones_view = None
        self.matriculas_view = None
        self.consultas_view = None
        
        # Frame actual
        self.current_frame = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista principal"""
        # Configurar estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = ttk.Frame(self.window)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(
            header_frame, 
            text="MiniSIGA - Sistema de Información de Gestión Académica",
            font=('Arial', 16, 'bold')
        )
        title_label.pack(side=tk.LEFT)
        
        # Botón de exportar
        export_btn = ttk.Button(
            header_frame,
            text="Exportar a JSON",
            command=self.export_data
        )
        export_btn.pack(side=tk.RIGHT)
        
        # Notebook para las pestañas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Crear pestañas
        self.create_tabs()
        
        # Configurar cierre de ventana
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_tabs(self):
        """Crea las pestañas del notebook"""
        # Dashboard
        dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(dashboard_frame, text="📊 Dashboard")
        self.dashboard_view = DashboardView(dashboard_frame)
        
        # Estudiantes
        estudiantes_frame = ttk.Frame(self.notebook)
        self.notebook.add(estudiantes_frame, text="👥 Estudiantes")
        self.estudiantes_view = EstudiantesView(estudiantes_frame)
        
        # Cursos
        cursos_frame = ttk.Frame(self.notebook)
        self.notebook.add(cursos_frame, text="📚 Cursos")
        self.cursos_view = CursosView(cursos_frame)
        
        # Inscripciones
        inscripciones_frame = ttk.Frame(self.notebook)
        self.notebook.add(inscripciones_frame, text="📝 Inscripciones")
        self.inscripciones_view = InscripcionesView(inscripciones_frame)
        
        # Matrículas
        matriculas_frame = ttk.Frame(self.notebook)
        self.notebook.add(matriculas_frame, text="🎓 Matrículas")
        self.matriculas_view = MatriculasView(matriculas_frame)
        
        # Consultas y Reportes
        consultas_frame = ttk.Frame(self.notebook)
        self.notebook.add(consultas_frame, text="📈 Consultas/Reportes")
        self.consultas_view = ConsultasView(consultas_frame)
    
    def set_controller(self, controller):
        """Establece el controlador para todas las vistas"""
        self.controller = controller
        
        # Establecer controlador en todas las vistas
        if self.dashboard_view:
            self.dashboard_view.set_controller(controller)
        if self.estudiantes_view:
            self.estudiantes_view.set_controller(controller)
        if self.cursos_view:
            self.cursos_view.set_controller(controller)
        if self.inscripciones_view:
            self.inscripciones_view.set_controller(controller)
        if self.matriculas_view:
            self.matriculas_view.set_controller(controller)
        if self.consultas_view:
            self.consultas_view.set_controller(controller)
    
    def export_data(self):
        """Exporta los datos a JSON"""
        if self.controller:
            self.controller.export_to_json()
    
    def refresh_all_views(self):
        """Refresca todas las vistas"""
        if self.dashboard_view:
            self.dashboard_view.refresh_data()
        if self.estudiantes_view:
            self.estudiantes_view.refresh_data()
        if self.cursos_view:
            self.cursos_view.refresh_data()
        if self.inscripciones_view:
            self.inscripciones_view.refresh_data()
        if self.matriculas_view:
            self.matriculas_view.refresh_data()
        if self.consultas_view:
            self.consultas_view.refresh_data()
    
    def on_closing(self):
        """Maneja el cierre de la aplicación"""
        if self.ask_confirmation("Salir", "¿Está seguro que desea salir?\nLos datos se guardarán automáticamente."):
            if self.controller:
                self.controller.save_all_data()
            self.window.destroy()
    
    def run(self):
        """Ejecuta la aplicación"""
        self.window.mainloop()