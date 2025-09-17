# src/views/dashboard_view.py
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.style as style
from src.views.base_view import BaseView

# Configurar estilo de matplotlib
plt.style.use('default')
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 11
plt.rcParams['axes.labelsize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

class DashboardView(BaseView):
    """Vista del dashboard con KPIs y gráficos"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.notas_chart = None
        self.cursos_chart = None
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del dashboard"""
        # Frame principal con scrollbar
        main_canvas = tk.Canvas(self.parent, bg='white')
        scrollbar = ttk.Scrollbar(self.parent, orient="vertical", command=main_canvas.yview)
        scrollable_frame = ttk.Frame(main_canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_frame = ttk.Frame(scrollable_frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text="Dashboard - Sistema MiniSIGA",
            font=('Arial', 16, 'bold')
        )
        title_label.pack(pady=(0, 20))
        
        # Frame para KPIs
        kpis_frame = ttk.LabelFrame(main_frame, text="Indicadores Clave (KPIs)")
        kpis_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Grid para KPIs
        kpis_grid = ttk.Frame(kpis_frame)
        kpis_grid.pack(fill=tk.X, padx=15, pady=15)
        
        # KPI Cards - 3 columnas, 2 filas
        self.create_kpi_card(kpis_grid, "Total Estudiantes", "0", 0, 0, '#4CAF50')
        self.create_kpi_card(kpis_grid, "Total Cursos", "0", 0, 1, '#2196F3')
        self.create_kpi_card(kpis_grid, "Total Inscripciones", "0", 0, 2, '#FF9800')
        self.create_kpi_card(kpis_grid, "Total Matrículas", "0", 1, 0, '#9C27B0')
        self.create_kpi_card(kpis_grid, "Promedio Global", "0.0", 1, 1, '#F44336')
        self.create_kpi_card(kpis_grid, "Tasa Aprobación", "0%", 1, 2, '#607D8B')
        
        # Frame para gráficos
        charts_frame = ttk.LabelFrame(main_frame, text="Análisis Visual")
        charts_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Notebook para gráficos con mejor distribución
        charts_notebook = ttk.Notebook(charts_frame)
        charts_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña de distribución de notas
        notas_frame = ttk.Frame(charts_notebook)
        charts_notebook.add(notas_frame, text="📊 Distribución de Notas")
        self.create_notas_chart(notas_frame)
        
        # Pestaña de estudiantes por curso
        cursos_frame = ttk.Frame(charts_notebook)
        charts_notebook.add(cursos_frame, text="👥 Estudiantes por Curso")
        self.create_cursos_chart(cursos_frame)
        
        # Pestaña de estadísticas avanzadas
        stats_frame = ttk.Frame(charts_notebook)
        charts_notebook.add(stats_frame, text="📈 Estadísticas")
        self.create_stats_view(stats_frame)
        
        # Botones de acción rápida
        actions_frame = ttk.LabelFrame(main_frame, text="Acciones Rápidas")
        actions_frame.pack(fill=tk.X)
        
        buttons_frame = ttk.Frame(actions_frame)
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Botones con iconos
        ttk.Button(
            buttons_frame,
            text="👤 Nuevo Estudiante",
            command=self.quick_new_student,
            width=18
        ).pack(side=tk.LEFT, padx=(0, 8))
        
        ttk.Button(
            buttons_frame,
            text="📝 Nueva Inscripción",
            command=self.quick_new_inscription,
            width=18
        ).pack(side=tk.LEFT, padx=(0, 8))
        
        ttk.Button(
            buttons_frame,
            text="📊 Asignar Nota",
            command=self.quick_assign_grade,
            width=18
        ).pack(side=tk.LEFT, padx=(0, 8))
        
        ttk.Button(
            buttons_frame,
            text="🔄 Actualizar",
            command=self.refresh_data,
            width=15
        ).pack(side=tk.RIGHT)
        
        # Configurar canvas y scrollbar
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        main_canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def create_kpi_card(self, parent, title, value, row, col, color='#2196F3'):
        """Crea una tarjeta KPI mejorada"""
        card_frame = ttk.Frame(parent)
        card_frame.grid(row=row, column=col, padx=8, pady=8, sticky="ew")
        
        # Configurar peso de columnas
        parent.grid_columnconfigure(col, weight=1)
        
        # Frame interno con borde
        inner_frame = tk.Frame(card_frame, relief=tk.SOLID, borderwidth=1, bg='white')
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Título con color
        title_label = tk.Label(
            inner_frame,
            text=title,
            font=('Arial', 9, 'bold'),
            bg='white',
            fg='#333333'
        )
        title_label.pack(pady=(12, 4))
        
        # Valor con color personalizado
        value_label = tk.Label(
            inner_frame,
            text=value,
            font=('Arial', 18, 'bold'),
            foreground=color,
            bg='white'
        )
        value_label.pack(pady=(0, 12))
        
        # Guardar referencia para actualizar
        setattr(self, f"kpi_{title.lower().replace(' ', '_').replace('ó', 'o')}", value_label)
    
    def create_notas_chart(self, parent):
        """Crea el gráfico de distribución de notas mejorado"""
        # Frame para el gráfico
        chart_frame = ttk.Frame(parent)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear figura de matplotlib con mejor tamaño
        fig, ax = plt.subplots(figsize=(10, 6))
        fig.patch.set_facecolor('white')
        
        # Datos iniciales
        categories = ['Reprobados\n(< 3.0)', 'Aceptable\n(3.0-3.4)', 'Bueno\n(3.5-3.9)', 'Sobresaliente\n(4.0-4.4)', 'Excelente\n(4.5-5.0)']
        values = [0, 0, 0, 0, 0]
        colors = ['#f44336', '#ff9800', '#ffeb3b', '#4caf50', '#2e7d32']
        
        bars = ax.bar(categories, values, color=colors, alpha=0.8, edgecolor='white', linewidth=1)
        
        # Mejorar el formato del gráfico
        ax.set_title('Distribución de Notas por Categoría', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel('Número de Estudiantes', fontsize=11)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        
        # Ajustar etiquetas
        plt.setp(ax.get_xticklabels(), rotation=0, ha='center')
        
        # Añadir valores en las barras
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                       f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        
        # Integrar con tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Guardar referencia
        self.notas_chart = (fig, ax, bars, canvas)
    
    def create_cursos_chart(self, parent):
        """Crea el gráfico de estudiantes por curso mejorado"""
        # Frame para el gráfico
        chart_frame = ttk.Frame(parent)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear figura de matplotlib
        fig, ax = plt.subplots(figsize=(10, 6))
        fig.patch.set_facecolor('white')
        
        # Datos iniciales
        ax.text(0.5, 0.5, 'Cargando datos de cursos...', 
               horizontalalignment='center', verticalalignment='center',
               transform=ax.transAxes, fontsize=12, color='gray')
        
        ax.set_title('Número de Estudiantes por Curso', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel('Número de Estudiantes', fontsize=11)
        ax.set_xlabel('Cursos', fontsize=11)
        
        plt.tight_layout()
        
        # Integrar con tkinter
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Guardar referencia
        self.cursos_chart = (fig, ax, canvas)
    
    def create_stats_view(self, parent):
        """Crea una vista de estadísticas adicionales"""
        # Frame principal
        stats_main = ttk.Frame(parent)
        stats_main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame izquierdo para estadísticas textuales
        left_frame = ttk.LabelFrame(stats_main, text="Resumen Estadístico")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Text widget para mostrar estadísticas
        stats_text = tk.Text(left_frame, height=15, width=35, font=('Courier', 10))
        stats_scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=stats_text.yview)
        stats_text.configure(yscrollcommand=stats_scrollbar.set)
        
        stats_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        stats_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        # Frame derecho para gráfico circular
        right_frame = ttk.LabelFrame(stats_main, text="Distribución Aprobados/Reprobados")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Gráfico circular
        fig_pie, ax_pie = plt.subplots(figsize=(6, 5))
        fig_pie.patch.set_facecolor('white')
        
        # Datos iniciales
        labels = ['Aprobados', 'Reprobados']
        sizes = [1, 1]  # Datos temporales
        colors = ['#4caf50', '#f44336']
        explode = (0.05, 0.05)
        
        wedges, texts, autotexts = ax_pie.pie(sizes, explode=explode, labels=labels, colors=colors,
                                             autopct='%1.1f%%', shadow=True, startangle=90)
        
        ax_pie.set_title('Estado de Matrículas', fontsize=12, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # Integrar gráfico circular
        canvas_pie = FigureCanvasTkAgg(fig_pie, right_frame)
        canvas_pie.draw()
        canvas_pie.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Guardar referencias
        self.stats_text = stats_text
        self.pie_chart = (fig_pie, ax_pie, canvas_pie)
    
    def refresh_data(self):
        """Actualiza los datos del dashboard"""
        if not self.controller:
            return
        
        try:
            # Obtener estadísticas del controlador
            stats = self.controller.get_dashboard_stats()
            
            # Actualizar KPIs de forma segura
            self.update_kpi_safe('kpi_total_estudiantes', stats.get('total_estudiantes', 0))
            self.update_kpi_safe('kpi_total_cursos', stats.get('total_cursos', 0))
            self.update_kpi_safe('kpi_total_inscripciones', stats.get('total_inscripciones', 0))
            self.update_kpi_safe('kpi_total_matriculas', stats.get('total_matriculas', 0))
            self.update_kpi_safe('kpi_promedio_global', f"{stats.get('promedio_global', 0.0):.2f}")
            self.update_kpi_safe('kpi_tasa_aprobacion', f"{stats.get('tasa_aprobacion', 0.0):.1f}%")
            
            # Actualizar gráfico de notas
            self.update_notas_chart(stats.get('distribucion_notas', {}))
            
            # Actualizar gráfico de cursos
            self.update_cursos_chart(stats.get('estudiantes_por_curso', {}))
            
            # Actualizar estadísticas textuales
            self.update_stats_text(stats)
            
            # Actualizar gráfico circular
            self.update_pie_chart(stats)
            
        except Exception as e:
            self.show_error("Error", f"Error al actualizar dashboard: {str(e)}")
    
    def update_kpi_safe(self, kpi_name, value):
        """Actualiza un KPI de forma segura"""
        try:
            if hasattr(self, kpi_name):
                kpi_widget = getattr(self, kpi_name)
                if kpi_widget and kpi_widget.winfo_exists():
                    kpi_widget.config(text=str(value))
        except Exception as e:
            print(f"Error updating KPI {kpi_name}: {e}")
    
    def update_notas_chart(self, distribucion):
        """Actualiza el gráfico de distribución de notas"""
        if not self.notas_chart:
            return
        
        try:
            fig, ax, bars, canvas = self.notas_chart
            
            # Nuevos valores
            values = [
                distribucion.get('reprobados', 0),
                distribucion.get('aceptable', 0),
                distribucion.get('bueno', 0),
                distribucion.get('sobresaliente', 0),
                distribucion.get('excelente', 0)
            ]
            
            # Actualizar barras
            max_val = max(values) if max(values) > 0 else 1
            
            for bar, value in zip(bars, values):
                bar.set_height(value)
            
            # Actualizar límites del eje y
            ax.set_ylim(0, max_val * 1.1)
            
            # Actualizar valores en las barras
            for bar in bars:
                # Remover textos anteriores
                for txt in ax.texts:
                    if txt.get_position()[0] == bar.get_x() + bar.get_width()/2.:
                        txt.remove()
            
            # Añadir nuevos valores
            for bar in bars:
                height = bar.get_height()
                if height > 0:
                    ax.text(bar.get_x() + bar.get_width()/2., height + max_val * 0.02,
                           f'{int(height)}', ha='center', va='bottom', fontweight='bold')
            
            # Redibujar
            canvas.draw()
            
        except Exception as e:
            print(f"Error updating notas chart: {e}")
    
    def update_cursos_chart(self, estudiantes_por_curso):
        """Actualiza el gráfico de estudiantes por curso"""
        if not self.cursos_chart:
            return
        
        try:
            fig, ax, canvas = self.cursos_chart
            
            # Limpiar gráfico anterior
            ax.clear()
            
            if estudiantes_por_curso and len(estudiantes_por_curso) > 0:
                # Limitar a los 10 cursos con más estudiantes para mejor visualización
                sorted_courses = sorted(estudiantes_por_curso.items(), 
                                      key=lambda x: x[1], reverse=True)[:10]
                
                if sorted_courses:
                    cursos = [item[0] for item in sorted_courses]
                    estudiantes = [item[1] for item in sorted_courses]
                    
                    # Acortar nombres de cursos muy largos
                    cursos_short = []
                    for curso in cursos:
                        if len(curso) > 20:
                            cursos_short.append(curso[:17] + '...')
                        else:
                            cursos_short.append(curso)
                    
                    bars = ax.bar(range(len(cursos_short)), estudiantes, 
                                 color='#2196f3', alpha=0.8, edgecolor='white', linewidth=1)
                    
                    ax.set_title('Número de Estudiantes por Curso (Top 10)', 
                               fontsize=14, fontweight='bold', pad=20)
                    ax.set_ylabel('Número de Estudiantes', fontsize=11)
                    ax.set_xlabel('Cursos', fontsize=11)
                    ax.set_xticks(range(len(cursos_short)))
                    ax.set_xticklabels(cursos_short, rotation=45, ha='right')
                    
                    # Añadir grid
                    ax.grid(axis='y', alpha=0.3, linestyle='--')
                    ax.set_axisbelow(True)
                    
                    # Añadir valores en las barras
                    for bar, value in zip(bars, estudiantes):
                        if value > 0:
                            ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.1,
                                   f'{value}', ha='center', va='bottom', fontweight='bold')
                else:
                    ax.text(0.5, 0.5, 'No hay cursos con estudiantes inscritos', 
                           horizontalalignment='center', verticalalignment='center',
                           transform=ax.transAxes, fontsize=12, color='gray')
            else:
                ax.text(0.5, 0.5, 'No hay datos de inscripciones disponibles', 
                       horizontalalignment='center', verticalalignment='center',
                       transform=ax.transAxes, fontsize=12, color='gray')
            
            plt.tight_layout()
            canvas.draw()
            
        except Exception as e:
            print(f"Error updating cursos chart: {e}")
    
    def update_stats_text(self, stats):
        """Actualiza el texto de estadísticas"""
        if not hasattr(self, 'stats_text'):
            return
            
        try:
            self.stats_text.delete(1.0, tk.END)
            
            # Formatear estadísticas
            stats_content = f"""
{'='*40}
  RESUMEN ESTADÍSTICO DEL SISTEMA
{'='*40}

📊 DATOS GENERALES:
   • Total de Estudiantes: {stats.get('total_estudiantes', 0)}
   • Total de Cursos: {stats.get('total_cursos', 0)}
   • Total de Inscripciones: {stats.get('total_inscripciones', 0)}
   • Total de Matrículas: {stats.get('total_matriculas', 0)}

📈 RENDIMIENTO ACADÉMICO:
   • Promedio Global: {stats.get('promedio_global', 0.0):.2f}
   • Tasa de Aprobación: {stats.get('tasa_aprobacion', 0.0):.1f}%

📋 DISTRIBUCIÓN DE NOTAS:
   • Reprobados (< 3.0): {stats.get('distribucion_notas', {}).get('reprobados', 0)}
   • Aceptable (3.0-3.4): {stats.get('distribucion_notas', {}).get('aceptable', 0)}
   • Bueno (3.5-3.9): {stats.get('distribucion_notas', {}).get('bueno', 0)}
   • Sobresaliente (4.0-4.4): {stats.get('distribucion_notas', {}).get('sobresaliente', 0)}
   • Excelente (4.5-5.0): {stats.get('distribucion_notas', {}).get('excelente', 0)}

👥 CURSOS MÁS POPULARES:
"""
            
            # Añadir información de cursos
            estudiantes_por_curso = stats.get('estudiantes_por_curso', {})
            if estudiantes_por_curso:
                sorted_courses = sorted(estudiantes_por_curso.items(), 
                                      key=lambda x: x[1], reverse=True)[:5]
                for i, (curso, cantidad) in enumerate(sorted_courses, 1):
                    # Acortar nombre si es muy largo
                    curso_name = curso[:35] + '...' if len(curso) > 35 else curso
                    stats_content += f"   {i}. {curso_name}: {cantidad} estudiantes\n"
            else:
                stats_content += "   No hay datos disponibles\n"
            
            stats_content += f"\n{'='*40}"
            
            self.stats_text.insert(1.0, stats_content)
            self.stats_text.config(state=tk.DISABLED)
            
        except Exception as e:
            print(f"Error updating stats text: {e}")
    
    def update_pie_chart(self, stats):
        """Actualiza el gráfico circular"""
        if not hasattr(self, 'pie_chart'):
            return
            
        try:
            fig_pie, ax_pie, canvas_pie = self.pie_chart
            
            # Limpiar gráfico anterior
            ax_pie.clear()
            
            # Obtener datos de aprobados/reprobados
            distribucion = stats.get('distribucion_notas', {})
            reprobados = distribucion.get('reprobados', 0)
            aprobados = (distribucion.get('aceptable', 0) + 
                        distribucion.get('bueno', 0) + 
                        distribucion.get('sobresaliente', 0) + 
                        distribucion.get('excelente', 0))
            
            if aprobados > 0 or reprobados > 0:
                labels = ['Aprobados', 'Reprobados']
                sizes = [aprobados, reprobados]
                colors = ['#4caf50', '#f44336']
                explode = (0.05, 0.05)
                
                # Filtrar valores cero
                filtered_data = [(label, size, color, exp) for label, size, color, exp 
                               in zip(labels, sizes, colors, explode) if size > 0]
                
                if filtered_data:
                    labels_f, sizes_f, colors_f, explode_f = zip(*filtered_data)
                    
                    wedges, texts, autotexts = ax_pie.pie(sizes_f, explode=explode_f, 
                                                         labels=labels_f, colors=colors_f,
                                                         autopct='%1.1f%%', shadow=True, 
                                                         startangle=90)
                    
                    # Mejorar formato de texto
                    for autotext in autotexts:
                        autotext.set_color('white')
                        autotext.set_fontweight('bold')
                        autotext.set_fontsize(10)
                else:
                    ax_pie.text(0.5, 0.5, 'Sin datos\ndisponibles', 
                               horizontalalignment='center', verticalalignment='center',
                               transform=ax_pie.transAxes, fontsize=12, color='gray')
            else:
                ax_pie.text(0.5, 0.5, 'No hay calificaciones\nregistradas', 
                           horizontalalignment='center', verticalalignment='center',
                           transform=ax_pie.transAxes, fontsize=12, color='gray')
            
            ax_pie.set_title('Estado de Matrículas', fontsize=12, fontweight='bold', pad=20)
            canvas_pie.draw()
            
        except Exception as e:
            print(f"Error updating pie chart: {e}")
    
    def quick_new_student(self):
        """Acción rápida para nuevo estudiante"""
        if self.controller:
            try:
                # Cambiar a la pestaña de estudiantes
                parent_notebook = self.parent.master
                if hasattr(parent_notebook, 'select'):
                    parent_notebook.select(1)  # Pestaña de estudiantes
            except:
                pass
    
    def quick_new_inscription(self):
        """Acción rápida para nueva inscripción"""
        if self.controller:
            try:
                # Cambiar a la pestaña de inscripciones
                parent_notebook = self.parent.master
                if hasattr(parent_notebook, 'select'):
                    parent_notebook.select(3)  # Pestaña de inscripciones
            except:
                pass
    
    def quick_assign_grade(self):
        """Acción rápida para asignar nota"""
        if self.controller:
            try:
                # Cambiar a la pestaña de matrículas
                parent_notebook = self.parent.master
                if hasattr(parent_notebook, 'select'):
                    parent_notebook.select(4)  # Pestaña de matrículas
            except:
                pass