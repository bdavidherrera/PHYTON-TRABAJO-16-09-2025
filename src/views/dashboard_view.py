# src/views/dashboard_view.py
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from src.views.base_view import BaseView

class DashboardView(BaseView):
    """Vista del dashboard con KPIs y gráficos"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del dashboard"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text="Dashboard - Indicadores Clave",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para KPIs
        kpis_frame = ttk.LabelFrame(main_frame, text="Indicadores Clave (KPIs)")
        kpis_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Grid para KPIs
        kpis_grid = ttk.Frame(kpis_frame)
        kpis_grid.pack(fill=tk.X, padx=10, pady=10)
        
        # KPI Cards
        self.create_kpi_card(kpis_grid, "Total Estudiantes", "0", 0, 0)
        self.create_kpi_card(kpis_grid, "Total Cursos", "0", 0, 1)
        self.create_kpi_card(kpis_grid, "Total Inscripciones", "0", 0, 2)
        self.create_kpi_card(kpis_grid, "Total Matrículas", "0", 1, 0)
        self.create_kpi_card(kpis_grid, "Promedio Global", "0.0", 1, 1)
        self.create_kpi_card(kpis_grid, "Tasa Aprobación", "0%", 1, 2)
        
        # Frame para gráficos
        charts_frame = ttk.LabelFrame(main_frame, text="Gráficos y Reportes")
        charts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Notebook para gráficos
        charts_notebook = ttk.Notebook(charts_frame)
        charts_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña de distribución de notas
        notas_frame = ttk.Frame(charts_notebook)
        charts_notebook.add(notas_frame, text="Distribución de Notas")
        self.create_notas_chart(notas_frame)
        
        # Pestaña de estudiantes por curso
        cursos_frame = ttk.Frame(charts_notebook)
        charts_notebook.add(cursos_frame, text="Estudiantes por Curso")
        self.create_cursos_chart(cursos_frame)
        
        # Botones de acción rápida
        actions_frame = ttk.LabelFrame(main_frame, text="Acciones Rápidas")
        actions_frame.pack(fill=tk.X, pady=(10, 0))
        
        buttons_frame = ttk.Frame(actions_frame)
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(
            buttons_frame,
            text="Nuevo Estudiante",
            command=self.quick_new_student
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="Nueva Inscripción",
            command=self.quick_new_inscription
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="Asignar Nota",
            command=self.quick_assign_grade
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="Actualizar Dashboard",
            command=self.refresh_data
        ).pack(side=tk.RIGHT)
    
    def create_kpi_card(self, parent, title, value, row, col):
        """Crea una tarjeta KPI"""
        card_frame = ttk.Frame(parent, relief=tk.RAISED, borderwidth=1)
        card_frame.grid(row=row, column=col, padx=10, pady=5, sticky="ew")
        
        # Configurar peso de columnas
        parent.grid_columnconfigure(col, weight=1)
        
        title_label = ttk.Label(
            card_frame,
            text=title,
            font=('Arial', 10, 'bold')
        )
        title_label.pack(pady=(10, 5))
        
        value_label = ttk.Label(
            card_frame,
            text=value,
            font=('Arial', 16, 'bold'),
            foreground='blue'
        )
        value_label.pack(pady=(0, 10))
        
        # Guardar referencia para actualizar
        setattr(self, f"kpi_{title.lower().replace(' ', '_')}", value_label)
    
    def create_notas_chart(self, parent):
        """Crea el gráfico de distribución de notas"""
        # Frame para el gráfico
        chart_frame = ttk.Frame(parent)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear figura de matplotlib
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Datos de ejemplo (se actualizarán con datos reales)
        categories = ['Reprobados\n(0.0-2.9)', 'Aceptable\n(3.0-3.4)', 'Bueno\n(3.5-3.9)', 'Sobresaliente\n(4.0-4.4)', 'Excelente\n(4.5-5.0)']
        values = [0, 0, 0, 0, 0]
        colors = ['#ff6b6b', '#ffa726', '#ffeb3b', '#66bb6a', '#4caf50']
        
        bars = ax.bar(categories, values, color=colors, alpha=0.8)
        ax.set_title('Distribución de Notas por Categoría', fontsize=14, fontweight='bold')
        ax.set_ylabel('Número de Estudiantes')
        ax.set_xlabel('Categorías de Notas')
        
        # Rotar etiquetas del eje x
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        # Integrar con tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Guardar referencia
        self.notas_chart = (fig, ax, bars)
    
    def create_cursos_chart(self, parent):
        """Crea el gráfico de estudiantes por curso"""
        # Frame para el gráfico
        chart_frame = ttk.Frame(parent)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear figura de matplotlib
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Datos de ejemplo (se actualizarán con datos reales)
        cursos = ['Sin datos']
        estudiantes = [0]
        
        bars = ax.bar(cursos, estudiantes, color='#2196f3', alpha=0.8)
        ax.set_title('Número de Estudiantes por Curso', fontsize=14, fontweight='bold')
        ax.set_ylabel('Número de Estudiantes')
        ax.set_xlabel('Cursos')
        
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        # Integrar con tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Guardar referencia
        self.cursos_chart = (fig, ax, bars)
    
    def refresh_data(self):
        """Actualiza los datos del dashboard"""
        if not self.controller:
            return
        
        try:
            # Obtener estadísticas del controlador
            stats = self.controller.get_dashboard_stats()
            
            # Actualizar KPIs
            if hasattr(self, 'kpi_total_estudiantes'):
                self.kpi_total_estudiantes.config(text=str(stats.get('total_estudiantes', 0)))
            if hasattr(self, 'kpi_total_cursos'):
                self.kpi_total_cursos.config(text=str(stats.get('total_cursos', 0)))
            if hasattr(self, 'kpi_total_inscripciones'):
                self.kpi_total_inscripciones.config(text=str(stats.get('total_inscripciones', 0)))
            if hasattr(self, 'kpi_total_matrículas'):
                self.kpi_total_matrículas.config(text=str(stats.get('total_matriculas', 0)))
            if hasattr(self, 'kpi_promedio_global'):
                self.kpi_promedio_global.config(text=f"{stats.get('promedio_global', 0.0):.2f}")
            if hasattr(self, 'kpi_tasa_aprobación'):
                self.kpi_tasa_aprobación.config(text=f"{stats.get('tasa_aprobacion', 0.0):.1f}%")
            
            # Actualizar gráfico de notas
            self.update_notas_chart(stats.get('distribucion_notas', {}))
            
            # Actualizar gráfico de cursos
            self.update_cursos_chart(stats.get('estudiantes_por_curso', {}))
            
        except Exception as e:
            self.show_error("Error", f"Error al actualizar dashboard: {str(e)}")
    
    def update_notas_chart(self, distribucion):
        """Actualiza el gráfico de distribución de notas"""
        if not hasattr(self, 'notas_chart'):
            return
        
        fig, ax, bars = self.notas_chart
        
        # Nuevos valores
        values = [
            distribucion.get('reprobados', 0),
            distribucion.get('aceptable', 0),
            distribucion.get('bueno', 0),
            distribucion.get('sobresaliente', 0),
            distribucion.get('excelente', 0)
        ]
        
        # Actualizar barras
        for bar, value in zip(bars, values):
            bar.set_height(value)
        
        # Actualizar límites del eje y
        ax.set_ylim(0, max(values) + 1 if max(values) > 0 else 1)
        
        # Redibujar
        fig.canvas.draw()
    
    def update_cursos_chart(self, estudiantes_por_curso):
        """Actualiza el gráfico de estudiantes por curso"""
        if not hasattr(self, 'cursos_chart'):
            return
        
        fig, ax, bars = self.cursos_chart
        
        # Limpiar gráfico anterior
        ax.clear()
        
        if estudiantes_por_curso:
            cursos = list(estudiantes_por_curso.keys())
            estudiantes = list(estudiantes_por_curso.values())
            
            bars = ax.bar(cursos, estudiantes, color='#2196f3', alpha=0.8)
            ax.set_title('Número de Estudiantes por Curso', fontsize=14, fontweight='bold')
            ax.set_ylabel('Número de Estudiantes')
            ax.set_xlabel('Cursos')
            
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        else:
            ax.text(0.5, 0.5, 'No hay datos disponibles', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, fontsize=12)
        
        plt.tight_layout()
        fig.canvas.draw()
    
    def quick_new_student(self):
        """Acción rápida para nuevo estudiante"""
        if self.controller:
            # Cambiar a la pestaña de estudiantes
            parent_notebook = self.parent.master
            if hasattr(parent_notebook, 'select'):
                parent_notebook.select(1)  # Pestaña de estudiantes
    
    def quick_new_inscription(self):
        """Acción rápida para nueva inscripción"""
        if self.controller:
            # Cambiar a la pestaña de inscripciones
            parent_notebook = self.parent.master
            if hasattr(parent_notebook, 'select'):
                parent_notebook.select(3)  # Pestaña de inscripciones
    
    def quick_assign_grade(self):
        """Acción rápida para asignar nota"""
        if self.controller:
            # Cambiar a la pestaña de matrículas
            parent_notebook = self.parent.master
            if hasattr(parent_notebook, 'select'):
                parent_notebook.select(4)  # Pestaña de matrículas