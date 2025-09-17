# src/views/inscripciones_view.py
import tkinter as tk
from tkinter import ttk
from src.views.base_view import BaseView
from src.views.forms.inscripcion_form import InscripcionForm

class InscripcionesView(BaseView):
    """Vista para gestión de inscripciones"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.inscripciones_data = []
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista de inscripciones"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título y botones
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(
            header_frame,
            text="Gestión de Inscripciones",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(side=tk.LEFT)
        
        # Botones de acción
        buttons_frame = ttk.Frame(header_frame)
        buttons_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            buttons_frame,
            text="➕ Nueva",
            command=self.new_inscription
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="✏️ Editar",
            command=self.edit_inscription
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🗑️ Eliminar",
            command=self.delete_inscription
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🎓 Matricular",
            command=self.create_matricula
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🔄 Actualizar",
            command=self.refresh_data
        ).pack(side=tk.LEFT)
        
        # Frame de filtros
        filter_frame = ttk.LabelFrame(main_frame, text="Filtros")
        filter_frame.pack(fill=tk.X, pady=(0, 10))
        
        filter_content = ttk.Frame(filter_frame)
        filter_content.pack(fill=tk.X, padx=10, pady=10)
        
        # Filtro por estudiante
        ttk.Label(filter_content, text="Estudiante:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.filter_estudiante = ttk.Combobox(filter_content, width=25, state="readonly")
        self.filter_estudiante.grid(row=0, column=1, padx=(0, 10))
        
        # Filtro por curso
        ttk.Label(filter_content, text="Curso:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.filter_curso = ttk.Combobox(filter_content, width=25, state="readonly")
        self.filter_curso.grid(row=0, column=3, padx=(0, 10))
        
        # Filtro por estado
        ttk.Label(filter_content, text="Estado:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.filter_estado = ttk.Combobox(
            filter_content, 
            width=15, 
            values=['Todos', 'Pendiente', 'Matriculado'],
            state="readonly"
        )
        self.filter_estado.set('Todos')
        self.filter_estado.grid(row=0, column=5, padx=(0, 10))
        
        # Botones de filtro
        ttk.Button(
            filter_content,
            text="🔍 Filtrar",
            command=self.apply_filters
        ).grid(row=0, column=6, padx=(0, 5))
        
        ttk.Button(
            filter_content,
            text="🔄 Limpiar",
            command=self.clear_filters
        ).grid(row=0, column=7)
        
        # Notebook para diferentes vistas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña de todas las inscripciones
        all_frame = ttk.Frame(self.notebook)
        self.notebook.add(all_frame, text="📝 Todas las Inscripciones")
        self.create_inscripciones_table(all_frame)
        
        # Pestaña de inscripciones pendientes
        pending_frame = ttk.Frame(self.notebook)
        self.notebook.add(pending_frame, text="⏳ Pendientes de Matrícula")
        self.create_pending_table(pending_frame)
        
        # Frame de información
        info_frame = ttk.LabelFrame(main_frame, text="Información")
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        info_content = ttk.Frame(info_frame)
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        self.info_label = ttk.Label(
            info_content,
            text="Total inscripciones: 0 | Pendientes: 0 | Matriculadas: 0"
        )
        self.info_label.pack(side=tk.LEFT)
        
        # Validación de créditos
        self.credits_label = ttk.Label(
            info_content,
            text="Límite de créditos: 20",
            foreground='blue'
        )
        self.credits_label.pack(side=tk.RIGHT)
    
    def create_inscripciones_table(self, parent):
        """Crea la tabla de todas las inscripciones"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear Treeview
        columns = ('ID', 'Estudiante', 'Documento', 'Curso', 'Créditos', 'Fecha', 'Estado')
        self.tree_all = ttk.Treeview(table_frame, columns=columns, show='headings', height=12)
        
        # Configurar columnas
        self.tree_all.heading('ID', text='ID')
        self.tree_all.heading('Estudiante', text='Estudiante')
        self.tree_all.heading('Documento', text='Documento')
        self.tree_all.heading('Curso', text='Curso')
        self.tree_all.heading('Créditos', text='Créditos')
        self.tree_all.heading('Fecha', text='Fecha Inscripción')
        self.tree_all.heading('Estado', text='Estado')
        
        # Configurar ancho de columnas
        self.tree_all.column('ID', width=60)
        self.tree_all.column('Estudiante', width=150)
        self.tree_all.column('Documento', width=100)
        self.tree_all.column('Curso', width=200)
        self.tree_all.column('Créditos', width=70)
        self.tree_all.column('Fecha', width=100)
        self.tree_all.column('Estado', width=100)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree_all.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree_all.xview)
        self.tree_all.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Empaquetar
        self.tree_all.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bind eventos
        self.tree_all.bind('<Double-1>', self.on_double_click_all)
        self.tree_all.bind('<<TreeviewSelect>>', self.on_select_all)
    
    def create_pending_table(self, parent):
        """Crea la tabla de inscripciones pendientes"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear Treeview
        columns = ('ID', 'Estudiante', 'Documento', 'Curso', 'Créditos', 'Fecha')
        self.tree_pending = ttk.Treeview(table_frame, columns=columns, show='headings', height=12)
        
        # Configurar columnas
        self.tree_pending.heading('ID', text='ID')
        self.tree_pending.heading('Estudiante', text='Estudiante')
        self.tree_pending.heading('Documento', text='Documento')
        self.tree_pending.heading('Curso', text='Curso')
        self.tree_pending.heading('Créditos', text='Créditos')
        self.tree_pending.heading('Fecha', text='Fecha Inscripción')
        
        # Configurar ancho de columnas
        self.tree_pending.column('ID', width=60)
        self.tree_pending.column('Estudiante', width=150)
        self.tree_pending.column('Documento', width=100)
        self.tree_pending.column('Curso', width=200)
        self.tree_pending.column('Créditos', width=70)
        self.tree_pending.column('Fecha', width=100)
        
        # Scrollbars
        v_scrollbar2 = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree_pending.yview)
        h_scrollbar2 = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree_pending.xview)
        self.tree_pending.configure(yscrollcommand=v_scrollbar2.set, xscrollcommand=h_scrollbar2.set)
        
        # Empaquetar
        self.tree_pending.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar2.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar2.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bind eventos
        self.tree_pending.bind('<Double-1>', self.on_double_click_pending)
    
    def refresh_data(self):
        """Actualiza las tablas con los datos más recientes"""
        if not self.controller:
            return
        
        try:
            # Obtener datos del controlador
            self.inscripciones_data = self.controller.get_all_inscriptions()
            
            # Actualizar comboboxes de filtros
            self.update_filter_comboboxes()
            
            # Actualizar tabla de todas las inscripciones
            self.refresh_all_table()
            
            # Actualizar tabla de pendientes
            self.refresh_pending_table()
            
            # Actualizar información
            self.update_info_label()
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar inscripciones: {str(e)}")
    
    def update_filter_comboboxes(self):
        """Actualiza los comboboxes de filtros"""
        try:
            # Obtener estudiantes y cursos
            estudiantes = self.controller.get_all_students()
            cursos = self.controller.get_all_courses()
            
            # Actualizar combobox de estudiantes
            estudiantes_values = ['Todos'] + [f"{e.nombres} {e.apellidos}" for e in estudiantes]
            self.filter_estudiante['values'] = estudiantes_values
            if not self.filter_estudiante.get():
                self.filter_estudiante.set('Todos')
            
            # Actualizar combobox de cursos
            cursos_values = ['Todos'] + [f"{c.codigo} - {c.nombre}" for c in cursos]
            self.filter_curso['values'] = cursos_values
            if not self.filter_curso.get():
                self.filter_curso.set('Todos')
                
        except Exception as e:
            print(f"Error actualizando filtros: {e}")
    
    def refresh_all_table(self):
        """Actualiza la tabla de todas las inscripciones"""
        # Limpiar tabla
        for item in self.tree_all.get_children():
            self.tree_all.delete(item)
        
        # Llenar tabla
        for inscripcion_data in self.inscripciones_data:
            inscripcion, estudiante, curso, estado = inscripcion_data
            
            self.tree_all.insert('', tk.END, values=(
                inscripcion.id,
                f"{estudiante.nombres} {estudiante.apellidos}",
                estudiante.documento,
                f"{curso.codigo} - {curso.nombre}",
                curso.creditos,
                inscripcion.fecha_inscripcion,
                estado
            ))
    
    def refresh_pending_table(self):
        """Actualiza la tabla de inscripciones pendientes"""
        # Limpiar tabla
        for item in self.tree_pending.get_children():
            self.tree_pending.delete(item)
        
        # Llenar tabla solo con pendientes
        for inscripcion_data in self.inscripciones_data:
            inscripcion, estudiante, curso, estado = inscripcion_data
            
            if estado == 'Pendiente':
                self.tree_pending.insert('', tk.END, values=(
                    inscripcion.id,
                    f"{estudiante.nombres} {estudiante.apellidos}",
                    estudiante.documento,
                    f"{curso.codigo} - {curso.nombre}",
                    curso.creditos,
                    inscripcion.fecha_inscripcion
                ))
    
    def update_info_label(self):
        """Actualiza la etiqueta de información"""
        total = len(self.inscripciones_data)
        pendientes = sum(1 for _, _, _, estado in self.inscripciones_data if estado == 'Pendiente')
        matriculadas = total - pendientes
        
        self.info_label.config(
            text=f"Total inscripciones: {total} | Pendientes: {pendientes} | Matriculadas: {matriculadas}"
        )
    
    def new_inscription(self):
        """Abre el formulario para nueva inscripción"""
        form = InscripcionForm(self.parent, "Nueva Inscripción")
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def edit_inscription(self):
        """Edita la inscripción seleccionada"""
        # Determinar qué tabla está activa
        current_tab = self.notebook.index(self.notebook.select())
        
        if current_tab == 0:  # Tabla de todas
            selected = self.tree_all.selection()
            tree = self.tree_all
        else:  # Tabla de pendientes
            selected = self.tree_pending.selection()
            tree = self.tree_pending
        
        if not selected:
            self.show_warning("Advertencia", "Seleccione una inscripción para editar")
            return
        
        item = tree.item(selected[0])
        inscription_id = item['values'][0]
        
        # Buscar inscripción
        inscripcion = None
        for insc_data in self.inscripciones_data:
            if insc_data[0].id == inscription_id:
                inscripcion = insc_data[0]
                break
        
        if not inscripcion:
            self.show_error("Error", "No se encontró la inscripción seleccionada")
            return
        
        form = InscripcionForm(self.parent, "Editar Inscripción", inscripcion)
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def delete_inscription(self):
        """Elimina la inscripción seleccionada"""
        # Determinar qué tabla está activa
        current_tab = self.notebook.index(self.notebook.select())
        
        if current_tab == 0:  # Tabla de todas
            selected = self.tree_all.selection()
            tree = self.tree_all
        else:  # Tabla de pendientes
            selected = self.tree_pending.selection()
            tree = self.tree_pending
        
        if not selected:
            self.show_warning("Advertencia", "Seleccione una inscripción para eliminar")
            return
        
        item = tree.item(selected[0])
        inscription_id = item['values'][0]
        student_name = item['values'][1]
        course_name = item['values'][3]
        
        if self.ask_confirmation(
            "Confirmar Eliminación",
            f"¿Está seguro que desea eliminar la inscripción:\n{student_name} en {course_name}?\n\nEsta acción no se puede deshacer."
        ):
            try:
                if self.controller.delete_inscription(inscription_id):
                    self.show_success("Éxito", "Inscripción eliminada correctamente")
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo eliminar la inscripción")
            except Exception as e:
                self.show_error("Error", f"Error al eliminar inscripción: {str(e)}")
    
    def create_matricula(self):
        """Crea una matrícula a partir de la inscripción seleccionada"""
        # Solo funciona en la tabla de pendientes
        current_tab = self.notebook.index(self.notebook.select())
        
        if current_tab == 0:
            self.show_warning("Advertencia", "Para matricular, seleccione una inscripción de la pestaña 'Pendientes de Matrícula'")
            return
        
        selected = self.tree_pending.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione una inscripción pendiente para matricular")
            return
        
        item = self.tree_pending.item(selected[0])
        inscription_id = item['values'][0]
        student_name = item['values'][1]
        course_name = item['values'][3]
        
        if self.ask_confirmation(
            "Confirmar Matrícula",
            f"¿Está seguro que desea matricular:\n{student_name} en {course_name}?"
        ):
            try:
                if self.controller.create_matricula_from_inscription(inscription_id):
                    self.show_success("Éxito", "Matrícula creada correctamente")
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo crear la matrícula")
            except Exception as e:
                self.show_error("Error", f"Error al crear matrícula: {str(e)}")
    
    def apply_filters(self):
        """Aplica los filtros seleccionados"""
        try:
            estudiante_filter = self.filter_estudiante.get()
            curso_filter = self.filter_curso.get()
            estado_filter = self.filter_estado.get()
            
            # Filtrar datos
            filtered_data = []
            
            for inscripcion_data in self.inscripciones_data:
                inscripcion, estudiante, curso, estado = inscripcion_data
                
                # Aplicar filtros
                if estudiante_filter != 'Todos':
                    student_name = f"{estudiante.nombres} {estudiante.apellidos}"
                    if student_name != estudiante_filter:
                        continue
                
                if curso_filter != 'Todos':
                    course_name = f"{curso.codigo} - {curso.nombre}"
                    if course_name != curso_filter:
                        continue
                
                if estado_filter != 'Todos':
                    if estado != estado_filter:
                        continue
                
                filtered_data.append(inscripcion_data)
            
            # Mostrar resultados filtrados
            self.show_filtered_results(filtered_data)
            
        except Exception as e:
            self.show_error("Error", f"Error al aplicar filtros: {str(e)}")
    
    def show_filtered_results(self, filtered_data):
        """Muestra los resultados filtrados"""
        # Limpiar tabla de todas las inscripciones
        for item in self.tree_all.get_children():
            self.tree_all.delete(item)
        
        # Mostrar resultados filtrados
        for inscripcion_data in filtered_data:
            inscripcion, estudiante, curso, estado = inscripcion_data
            
            self.tree_all.insert('', tk.END, values=(
                inscripcion.id,
                f"{estudiante.nombres} {estudiante.apellidos}",
                estudiante.documento,
                f"{curso.codigo} - {curso.nombre}",
                curso.creditos,
                inscripcion.fecha_inscripcion,
                estado
            ))
        
        # Actualizar información
        total = len(filtered_data)
        pendientes = sum(1 for _, _, _, estado in filtered_data if estado == 'Pendiente')
        matriculadas = total - pendientes
        
        self.info_label.config(
            text=f"Resultados filtrados: {total} | Pendientes: {pendientes} | Matriculadas: {matriculadas}"
        )
    
    def clear_filters(self):
        """Limpia los filtros y muestra todas las inscripciones"""
        self.filter_estudiante.set('Todos')
        self.filter_curso.set('Todos')
        self.filter_estado.set('Todos')
        self.refresh_data()
    
    def on_double_click_all(self, event):
        """Maneja el doble click en la tabla de todas las inscripciones"""
        self.edit_inscription()
    
    def on_double_click_pending(self, event):
        """Maneja el doble click en la tabla de pendientes"""
        self.create_matricula()
    
    def on_select_all(self, event):
        """Maneja la selección en la tabla de todas las inscripciones"""
        selected = self.tree_all.selection()
        if selected:
            item = self.tree_all.item(selected[0])
            student_name = item['values'][1]
            course_name = item['values'][3]
            
            # Mostrar información de créditos del estudiante
            try:
                # Extraer documento del estudiante para buscar créditos
                documento = item['values'][2]
                estudiante = self.controller.search_student_by_document(documento)
                if estudiante:
                    creditos_inscritos = self.controller.get_student_enrolled_credits(estudiante.id)
                    creditos_disponibles = 20 - creditos_inscritos  # Límite actualizado a 20
                    
                    self.credits_label.config(
                        text=f"Créditos inscritos: {creditos_inscritos}/20 | Disponibles: {creditos_disponibles}",
                        foreground='green' if creditos_disponibles > 0 else 'red'
                    )
            except:
                self.credits_label.config(text="Límite de créditos: 20", foreground='blue')