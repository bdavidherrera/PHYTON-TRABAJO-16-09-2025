# src/views/consultas_view.py
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from src.views.base_view import BaseView

class ConsultasView(BaseView):
    """Vista para consultas y reportes"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista de consultas"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text="Consultas y Reportes",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(0, 20))
        
        # Notebook para diferentes tipos de consultas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña de búsquedas
        search_frame = ttk.Frame(self.notebook)
        self.notebook.add(search_frame, text="🔍 Búsquedas")
        self.create_search_tab(search_frame)
        
        # Pestaña de reportes
        reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(reports_frame, text="📊 Reportes")
        self.create_reports_tab(reports_frame)
        
        # Pestaña de gráficos
        charts_frame = ttk.Frame(self.notebook)
        self.notebook.add(charts_frame, text="📈 Gráficos")
        self.create_charts_tab(charts_frame)
    
    def create_search_tab(self, parent):
        """Crea la pestaña de búsquedas"""
        # Frame principal
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Sección de búsqueda por documento
        doc_frame = ttk.LabelFrame(main_frame, text="Búsqueda por Documento")
        doc_frame.pack(fill=tk.X, pady=(0, 10))
        
        doc_content = ttk.Frame(doc_frame)
        doc_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(doc_content, text="Documento:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_doc_var = tk.StringVar()
        self.search_doc_entry = ttk.Entry(doc_content, textvariable=self.search_doc_var, width=20)
        self.search_doc_entry.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(
            doc_content,
            text="🔍 Buscar",
            command=self.search_by_document
        ).grid(row=0, column=2)
        
        # Sección de búsqueda por correo
        email_frame = ttk.LabelFrame(main_frame, text="Búsqueda por Correo")
        email_frame.pack(fill=tk.X, pady=(0, 10))
        
        email_content = ttk.Frame(email_frame)
        email_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(email_content, text="Correo:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_email_var = tk.StringVar()
        self.search_email_entry = ttk.Entry(email_content, textvariable=self.search_email_var, width=30)
        self.search_email_entry.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(
            email_content,
            text="🔍 Buscar",
            command=self.search_by_email
        ).grid(row=0, column=2)
        
        # Sección de búsqueda binaria por apellido
        lastname_frame = ttk.LabelFrame(main_frame, text="Búsqueda Binaria por Apellido")
        lastname_frame.pack(fill=tk.X, pady=(0, 10))
        
        lastname_content = ttk.Frame(lastname_frame)
        lastname_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(lastname_content, text="Apellido:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_lastname_var = tk.StringVar()
        self.search_lastname_entry = ttk.Entry(lastname_content, textvariable=self.search_lastname_var, width=20)
        self.search_lastname_entry.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(
            lastname_content,
            text="🔍 Buscar (Binario)",
            command=self.search_by_lastname_binary
        ).grid(row=0, column=2)
        
        # Área de resultados
        results_frame = ttk.LabelFrame(main_frame, text="Resultados de Búsqueda")
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear Treeview para resultados
        columns = ('Tipo', 'ID', 'Documento', 'Nombres', 'Apellidos', 'Correo', 'Información')
        self.search_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=8)
        
        # Configurar columnas
        for col in columns:
            self.search_tree.heading(col, text=col)
        
        self.search_tree.column('Tipo', width=100)
        self.search_tree.column('ID', width=60)
        self.search_tree.column('Documento', width=100)
        self.search_tree.column('Nombres', width=120)
        self.search_tree.column('Apellidos', width=120)
        self.search_tree.column('Correo', width=180)
        self.search_tree.column('Información', width=200)
        
        # Scrollbar para resultados
        search_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.search_tree.yview)
        self.search_tree.configure(yscrollcommand=search_scrollbar.set)
        
        self.search_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        search_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
    
    def create_reports_tab(self, parent):
        """Crea la pestaña de reportes"""
        # Frame principal
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Botones de reportes
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="📋 Estudiantes Ordenados por Apellido",
            command=self.report_students_by_lastname
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="🏆 Top Promedios por Curso",
            command=self.report_top_grades
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="❌ Estudiantes Reprobados",
            command=self.report_failed_students
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="📧 Dominios de Correo",
            command=self.report_email_domains
        ).pack(side=tk.LEFT)
        
        # Sección de créditos por estudiante
        credits_frame = ttk.LabelFrame(main_frame, text="Consulta de Créditos por Estudiante")
        credits_frame.pack(fill=tk.X, pady=(0, 10))
        
        credits_content = ttk.Frame(credits_frame)
        credits_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(credits_content, text="Estudiante:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.credits_student_var = tk.StringVar()
        self.credits_student_combo = ttk.Combobox(
            credits_content, 
            textvariable=self.credits_student_var, 
            width=30,
            state="readonly"
        )
        self.credits_student_combo.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(
            credits_content,
            text="📊 Consultar Créditos",
            command=self.report_student_credits
        ).grid(row=0, column=2)
        
        # Área de resultados de reportes
        reports_results_frame = ttk.LabelFrame(main_frame, text="Resultados de Reportes")
        reports_results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear Treeview para reportes
        self.reports_tree = ttk.Treeview(reports_results_frame, show='tree headings', height=12)
        
        # Scrollbar para reportes
        reports_scrollbar = ttk.Scrollbar(reports_results_frame, orient=tk.VERTICAL, command=self.reports_tree.yview)
        self.reports_tree.configure(yscrollcommand=reports_scrollbar.set)
        
        self.reports_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        reports_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
    
    def create_charts_tab(self, parent):
        """Crea la pestaña de gráficos"""
        # Frame principal
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Botones de gráficos
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="📊 Distribución de Aprobados/Reprobados",
            command=self.chart_pass_fail_distribution
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="📈 Top 3 Promedios por Curso",
            command=self.chart_top_grades_by_course
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            buttons_frame,
            text="🔄 Actualizar Gráficos",
            command=self.refresh_charts
        ).pack(side=tk.RIGHT)
        
        # Frame para gráficos
        self.charts_frame = ttk.Frame(main_frame)
        self.charts_frame.pack(fill=tk.BOTH, expand=True)
    
    def refresh_data(self):
        """Actualiza los datos de las consultas"""
        if not self.controller:
            return
        
        try:
            # Actualizar combobox de estudiantes para consulta de créditos
            estudiantes = self.controller.get_all_students()
            estudiantes_values = [f"{e.nombres} {e.apellidos} ({e.documento})" for e in estudiantes]
            self.credits_student_combo['values'] = estudiantes_values
            
        except Exception as e:
            self.show_error("Error", f"Error al actualizar datos: {str(e)}")
    
    def search_by_document(self):
        """Busca estudiante por documento"""
        documento = self.search_doc_var.get().strip()
        if not documento:
            self.show_warning("Advertencia", "Ingrese un número de documento")
            return
        
        try:
            estudiante = self.controller.search_student_by_document(documento)
            
            # Limpiar resultados anteriores
            for item in self.search_tree.get_children():
                self.search_tree.delete(item)
            
            if estudiante:
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.search_tree.insert('', tk.END, values=(
                    'Documento',
                    estudiante.id,
                    estudiante.documento,
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    f"Edad: {edad} años"
                ))
                self.show_success("Éxito", "Estudiante encontrado")
            else:
                self.show_warning("No encontrado", f"No se encontró estudiante con documento: {documento}")
                
        except Exception as e:
            self.show_error("Error", f"Error en la búsqueda: {str(e)}")
    
    def search_by_email(self):
        """Busca estudiante por correo"""
        correo = self.search_email_var.get().strip()
        if not correo:
            self.show_warning("Advertencia", "Ingrese un correo electrónico")
            return
        
        try:
            estudiante = self.controller.search_student_by_email(correo)
            
            # Limpiar resultados anteriores
            for item in self.search_tree.get_children():
                self.search_tree.delete(item)
            
            if estudiante:
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.search_tree.insert('', tk.END, values=(
                    'Correo',
                    estudiante.id,
                    estudiante.documento,
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    f"Edad: {edad} años"
                ))
                self.show_success("Éxito", "Estudiante encontrado")
            else:
                self.show_warning("No encontrado", f"No se encontró estudiante con correo: {correo}")
                
        except Exception as e:
            self.show_error("Error", f"Error en la búsqueda: {str(e)}")
    
    def search_by_lastname_binary(self):
        """Busca estudiante por apellido usando búsqueda binaria"""
        apellido = self.search_lastname_var.get().strip()
        if not apellido:
            self.show_warning("Advertencia", "Ingrese un apellido")
            return
        
        try:
            estudiante = self.controller.search_student_by_lastname_binary(apellido)
            
            # Limpiar resultados anteriores
            for item in self.search_tree.get_children():
                self.search_tree.delete(item)
            
            if estudiante:
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.search_tree.insert('', tk.END, values=(
                    'Apellido (Binario)',
                    estudiante.id,
                    estudiante.documento,
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    f"Edad: {edad} años"
                ))
                self.show_success("Éxito", "Estudiante encontrado con búsqueda binaria")
            else:
                self.show_warning("No encontrado", f"No se encontró estudiante con apellido: {apellido}")
                
        except Exception as e:
            self.show_error("Error", f"Error en la búsqueda binaria: {str(e)}")
    
    def report_students_by_lastname(self):
        """Genera reporte de estudiantes ordenados por apellido"""
        try:
            estudiantes = self.controller.get_students_sorted_by_lastname()
            
            # Configurar columnas del reporte
            self.reports_tree['columns'] = ('Posición', 'Apellidos', 'Nombres', 'Documento', 'Correo', 'Edad')
            self.reports_tree['show'] = 'headings'
            
            for col in self.reports_tree['columns']:
                self.reports_tree.heading(col, text=col)
                self.reports_tree.column(col, width=120)
            
            # Limpiar resultados anteriores
            for item in self.reports_tree.get_children():
                self.reports_tree.delete(item)
            
            # Llenar con datos
            for i, estudiante in enumerate(estudiantes, 1):
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.reports_tree.insert('', tk.END, values=(
                    i,
                    estudiante.apellidos,
                    estudiante.nombres,
                    estudiante.documento,
                    estudiante.correo,
                    edad
                ))
            
            self.show_success("Éxito", f"Reporte generado: {len(estudiantes)} estudiantes ordenados por apellido")
            
        except Exception as e:
            self.show_error("Error", f"Error al generar reporte: {str(e)}")
    
    def report_top_grades(self):
        """Genera reporte de top promedios por curso"""
        # Crear diálogo para seleccionar curso
        self.show_course_selection_dialog()
    
    def show_course_selection_dialog(self):
        """Muestra diálogo para seleccionar curso para top promedios"""
        dialog = tk.Toplevel(self.parent)
        dialog.title("Seleccionar Curso")
        dialog.geometry("400x200")
        self.center_window(dialog, 400, 200)
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # Frame principal
        main_frame = ttk.Frame(dialog)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        ttk.Label(main_frame, text="Seleccione un curso para ver el top de promedios:").pack(pady=(0, 10))
        
        # Combobox de cursos
        course_var = tk.StringVar()
        course_combo = ttk.Combobox(main_frame, textvariable=course_var, width=40, state="readonly")
        
        try:
            cursos = self.controller.get_all_courses()
            course_values = [f"{c.codigo} - {c.nombre}" for c in cursos]
            course_combo['values'] = course_values
        except:
            course_combo['values'] = []
        
        course_combo.pack(pady=(0, 20))
        
        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack()
        
        def generate_report():
            selected = course_var.get()
            if not selected:
                self.show_warning("Advertencia", "Seleccione un curso")
                return
            
            codigo_curso = selected.split(' - ')[0]
            dialog.destroy()
            self.generate_top_grades_report(codigo_curso)
        
        ttk.Button(buttons_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.RIGHT, padx=(10, 0))
        ttk.Button(buttons_frame, text="Generar Reporte", command=generate_report).pack(side=tk.RIGHT)
    
    def generate_top_grades_report(self, codigo_curso):
        """Genera el reporte de top promedios para un curso específico"""
        try:
            top_students = self.controller.get_top_grades_by_course(codigo_curso, 3)
            
            # Configurar columnas del reporte
            self.reports_tree['columns'] = ('Posición', 'Estudiante', 'Documento', 'Nota', 'Estado')
            self.reports_tree['show'] = 'headings'
            
            for col in self.reports_tree['columns']:
                self.reports_tree.heading(col, text=col)
            
            self.reports_tree.column('Posición', width=80)
            self.reports_tree.column('Estudiante', width=200)
            self.reports_tree.column('Documento', width=100)
            self.reports_tree.column('Nota', width=80)
            self.reports_tree.column('Estado', width=100)
            
            # Limpiar resultados anteriores
            for item in self.reports_tree.get_children():
                self.reports_tree.delete(item)
            
            # Llenar con datos
            for i, (estudiante, nota) in enumerate(top_students, 1):
                estado = "Aprobado" if nota >= 3.0 else "Reprobado"
                self.reports_tree.insert('', tk.END, values=(
                    f"#{i}",
                    f"{estudiante.nombres} {estudiante.apellidos}",
                    estudiante.documento,
                    f"{nota:.2f}",
                    estado
                ))
            
            if top_students:
                self.show_success("Éxito", f"Top {len(top_students)} promedios generado para el curso {codigo_curso}")
            else:
                self.show_warning("Sin datos", f"No hay notas registradas para el curso {codigo_curso}")
                
        except Exception as e:
            self.show_error("Error", f"Error al generar reporte: {str(e)}")
    
    def report_failed_students(self):
        """Genera reporte de estudiantes reprobados"""
        try:
            failed_students = self.controller.get_failed_students()
            
            # Configurar columnas del reporte
            self.reports_tree['columns'] = ('Estudiante', 'Documento', 'Curso', 'Nota', 'Docente')
            self.reports_tree['show'] = 'headings'
            
            for col in self.reports_tree['columns']:
                self.reports_tree.heading(col, text=col)
                self.reports_tree.column(col, width=150)
            
            # Limpiar resultados anteriores
            for item in self.reports_tree.get_children():
                self.reports_tree.delete(item)
            
            # Llenar con datos
            for estudiante, curso, nota in failed_students:
                self.reports_tree.insert('', tk.END, values=(
                    f"{estudiante.nombres} {estudiante.apellidos}",
                    estudiante.documento,
                    f"{curso.codigo} - {curso.nombre}",
                    f"{nota:.2f}",
                    curso.docente
                ))
            
            if failed_students:
                self.show_success("Éxito", f"Reporte generado: {len(failed_students)} estudiantes reprobados")
            else:
                self.show_success("Sin reprobados", "No hay estudiantes reprobados registrados")
                
        except Exception as e:
            self.show_error("Error", f"Error al generar reporte: {str(e)}")
    
    def report_email_domains(self):
        """Genera reporte de dominios de correo únicos"""
        try:
            domains = self.controller.get_unique_email_domains()
            
            # Configurar columnas del reporte
            self.reports_tree['columns'] = ('Dominio', 'Cantidad de Usuarios')
            self.reports_tree['show'] = 'headings'
            
            for col in self.reports_tree['columns']:
                self.reports_tree.heading(col, text=col)
                self.reports_tree.column(col, width=200)
            
            # Limpiar resultados anteriores
            for item in self.reports_tree.get_children():
                self.reports_tree.delete(item)
            
            # Contar usuarios por dominio
            estudiantes = self.controller.get_all_students()
            domain_count = {}
            
            for estudiante in estudiantes:
                if '@' in estudiante.correo:
                    domain = estudiante.correo.split('@')[1]
                    domain_count[domain] = domain_count.get(domain, 0) + 1
            
            # Llenar con datos
            for domain in domains:
                count = domain_count.get(domain, 0)
                self.reports_tree.insert('', tk.END, values=(domain, count))
            
            self.show_success("Éxito", f"Reporte generado: {len(domains)} dominios únicos encontrados")
            
        except Exception as e:
            self.show_error("Error", f"Error al generar reporte: {str(e)}")
    
    def report_student_credits(self):
        """Genera reporte de créditos de un estudiante"""
        selected = self.credits_student_var.get()
        if not selected:
            self.show_warning("Advertencia", "Seleccione un estudiante")
            return
        
        try:
            # Extraer documento
            documento = selected.split('(')[-1].split(')')[0]
            estudiante = self.controller.search_student_by_document(documento)
            
            if not estudiante:
                self.show_error("Error", "No se encontró el estudiante seleccionado")
                return
            
            # Obtener información de créditos
            creditos_inscritos = self.controller.get_student_enrolled_credits(estudiante.id)
            creditos_disponibles = 20 - creditos_inscritos  # Límite actualizado a 20
            
            # Obtener inscripciones del estudiante
            inscripciones = self.controller.get_student_inscriptions(estudiante.id)
            
            # Configurar columnas del reporte
            self.reports_tree['columns'] = ('Información', 'Valor')
            self.reports_tree['show'] = 'headings'
            
            for col in self.reports_tree['columns']:
                self.reports_tree.heading(col, text=col)
                self.reports_tree.column(col, width=250)
            
            # Limpiar resultados anteriores
            for item in self.reports_tree.get_children():
                self.reports_tree.delete(item)
            
            # Información general
            self.reports_tree.insert('', tk.END, values=("Estudiante", f"{estudiante.nombres} {estudiante.apellidos}"))
            self.reports_tree.insert('', tk.END, values=("Documento", estudiante.documento))
            self.reports_tree.insert('', tk.END, values=("Correo", estudiante.correo))
            self.reports_tree.insert('', tk.END, values=("", ""))  # Separador
            self.reports_tree.insert('', tk.END, values=("Créditos Inscritos", f"{creditos_inscritos}/20"))
            self.reports_tree.insert('', tk.END, values=("Créditos Disponibles", creditos_disponibles))
            self.reports_tree.insert('', tk.END, values=("", ""))  # Separador
            
            # Cursos inscritos
            for inscripcion, curso in inscripciones:
                self.reports_tree.insert('', tk.END, values=(
                    f"Curso: {curso.codigo} - {curso.nombre}",
                    f"{curso.creditos} créditos"
                ))
            
            self.show_success("Éxito", f"Reporte de créditos generado para {estudiante.nombres} {estudiante.apellidos}")
            
        except Exception as e:
            self.show_error("Error", f"Error al generar reporte: {str(e)}")
    
    def chart_pass_fail_distribution(self):
        """Genera gráfico de distribución de aprobados/reprobados"""
        try:
            # Limpiar frame de gráficos
            for widget in self.charts_frame.winfo_children():
                widget.destroy()
            
            # Obtener datos
            stats = self.controller.get_pass_fail_statistics()
            
            # Crear figura
            fig, ax = plt.subplots(figsize=(8, 6))
            
            labels = ['Aprobados', 'Reprobados']
            sizes = [stats.get('aprobados', 0), stats.get('reprobados', 0)]
            colors = ['#4caf50', '#f44336']
            explode = (0.1, 0)  # Explotar el primer segmento
            
            if sum(sizes) > 0:
                ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
                       shadow=True, startangle=90)
                ax.set_title('Distribución de Aprobados vs Reprobados', fontsize=14, fontweight='bold')
            else:
                ax.text(0.5, 0.5, 'No hay datos disponibles', 
                       horizontalalignment='center', verticalalignment='center',
                       transform=ax.transAxes, fontsize=12)
            
            # Integrar con tkinter
            canvas = FigureCanvasTkAgg(fig, self.charts_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            self.show_success("Éxito", "Gráfico de distribución generado")
            
        except Exception as e:
            self.show_error("Error", f"Error al generar gráfico: {str(e)}")
    
    def chart_top_grades_by_course(self):
        """Genera gráfico de top 3 promedios por curso"""
        try:
            # Limpiar frame de gráficos
            for widget in self.charts_frame.winfo_children():
                widget.destroy()
            
            # Obtener datos de todos los cursos
            cursos = self.controller.get_all_courses()
            
            # Crear figura
            fig, ax = plt.subplots(figsize=(12, 8))
            
            course_names = []
            top_grades = []
            
            for curso in cursos:
                top_students = self.controller.get_top_grades_by_course(curso.codigo, 1)  # Solo el mejor
                if top_students:
                    course_names.append(f"{curso.codigo}")
                    top_grades.append(top_students[0][1])  # La nota del mejor estudiante
            
            if course_names:
                bars = ax.bar(course_names, top_grades, color='#2196f3', alpha=0.8)
                ax.set_title('Mejor Promedio por Curso', fontsize=14, fontweight='bold')
                ax.set_ylabel('Nota')
                ax.set_xlabel('Cursos')
                ax.set_ylim(0, 5)
                
                # Agregar valores en las barras
                for bar, grade in zip(bars, top_grades):
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                           f'{grade:.2f}', ha='center', va='bottom')
                
                plt.xticks(rotation=45, ha='right')
            else:
                ax.text(0.5, 0.5, 'No hay datos de notas disponibles', 
                       horizontalalignment='center', verticalalignment='center',
                       transform=ax.transAxes, fontsize=12)
            
            plt.tight_layout()
            
            # Integrar con tkinter
            canvas = FigureCanvasTkAgg(fig, self.charts_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            self.show_success("Éxito", "Gráfico de top promedios generado")
            
        except Exception as e:
            self.show_error("Error", f"Error al generar gráfico: {str(e)}")
    
    def refresh_charts(self):
        """Actualiza todos los gráficos"""
        # Limpiar frame de gráficos
        for widget in self.charts_frame.winfo_children():
            widget.destroy()
        
        # Mostrar mensaje
        info_label = ttk.Label(
            self.charts_frame,
            text="Seleccione un tipo de gráfico para visualizar",
            font=('Arial', 12),
            foreground='gray'
        )
        info_label.pack(expand=True)