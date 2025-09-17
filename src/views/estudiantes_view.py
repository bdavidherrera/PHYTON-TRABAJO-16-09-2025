# src/views/estudiantes_view.py
import tkinter as tk
from tkinter import ttk
from src.views.base_view import BaseView
from src.views.forms.estudiante_form import EstudianteForm

class EstudiantesView(BaseView):
    """Vista para gestión de estudiantes"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.estudiantes_data = []
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista de estudiantes"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título y botones
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(
            header_frame,
            text="Gestión de Estudiantes",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(side=tk.LEFT)
        
        # Botones de acción
        buttons_frame = ttk.Frame(header_frame)
        buttons_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            buttons_frame,
            text="➕ Nuevo",
            command=self.new_student
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="✏️ Editar",
            command=self.edit_student
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🗑️ Eliminar",
            command=self.delete_student
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🔄 Actualizar",
            command=self.refresh_data
        ).pack(side=tk.LEFT)
        
        # Frame de búsqueda
        search_frame = ttk.LabelFrame(main_frame, text="Búsqueda y Filtros")
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        search_content = ttk.Frame(search_frame)
        search_content.pack(fill=tk.X, padx=10, pady=10)
        
        # Búsqueda por documento
        ttk.Label(search_content, text="Documento:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_documento = ttk.Entry(search_content, width=15)
        self.search_documento.grid(row=0, column=1, padx=(0, 10))
        
        # Búsqueda por correo
        ttk.Label(search_content, text="Correo:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.search_correo = ttk.Entry(search_content, width=20)
        self.search_correo.grid(row=0, column=3, padx=(0, 10))
        
        # Búsqueda por apellido
        ttk.Label(search_content, text="Apellido:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.search_apellido = ttk.Entry(search_content, width=15)
        self.search_apellido.grid(row=0, column=5, padx=(0, 10))
        
        # Botones de búsqueda
        ttk.Button(
            search_content,
            text="🔍 Buscar",
            command=self.search_students
        ).grid(row=0, column=6, padx=(0, 5))
        
        ttk.Button(
            search_content,
            text="🔄 Limpiar",
            command=self.clear_search
        ).grid(row=0, column=7)
        
        # Tabla de estudiantes
        table_frame = ttk.LabelFrame(main_frame, text="Lista de Estudiantes")
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear Treeview
        columns = ('ID', 'Documento', 'Nombres', 'Apellidos', 'Correo', 'Fecha Nacimiento', 'Edad')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        self.tree.heading('ID', text='ID')
        self.tree.heading('Documento', text='Documento')
        self.tree.heading('Nombres', text='Nombres')
        self.tree.heading('Apellidos', text='Apellidos')
        self.tree.heading('Correo', text='Correo')
        self.tree.heading('Fecha Nacimiento', text='Fecha Nac.')
        self.tree.heading('Edad', text='Edad')
        
        # Configurar ancho de columnas
        self.tree.column('ID', width=50)
        self.tree.column('Documento', width=100)
        self.tree.column('Nombres', width=120)
        self.tree.column('Apellidos', width=120)
        self.tree.column('Correo', width=180)
        self.tree.column('Fecha Nacimiento', width=100)
        self.tree.column('Edad', width=60)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Empaquetar tabla y scrollbars
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X, padx=10)
        
        # Bind doble click
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # Frame de información adicional
        info_frame = ttk.LabelFrame(main_frame, text="Información Adicional")
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        info_content = ttk.Frame(info_frame)
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        self.info_label = ttk.Label(
            info_content,
            text="Total de estudiantes: 0 | Seleccione un estudiante para ver más detalles"
        )
        self.info_label.pack(side=tk.LEFT)
        
        # Botón de ordenar por apellido
        ttk.Button(
            info_content,
            text="📋 Ordenar por Apellido",
            command=self.sort_by_lastname
        ).pack(side=tk.RIGHT)
    
    def refresh_data(self):
        """Actualiza la tabla con los datos más recientes"""
        if not self.controller:
            return
        
        try:
            # Obtener estudiantes del controlador
            self.estudiantes_data = self.controller.get_all_students()
            
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Llenar tabla
            for estudiante in self.estudiantes_data:
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.tree.insert('', tk.END, values=(
                    estudiante.id,
                    estudiante.documento,
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    estudiante.fecha_nacimiento,
                    edad
                ))
            
            # Actualizar información
            self.update_info_label()
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar estudiantes: {str(e)}")
    
    def update_info_label(self):
        """Actualiza la etiqueta de información"""
        total = len(self.estudiantes_data)
        selected = self.tree.selection()
        
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            info_text = f"Total: {total} | Seleccionado: {values[2]} {values[3]} - {values[4]}"
        else:
            info_text = f"Total de estudiantes: {total} | Seleccione un estudiante para ver más detalles"
        
        self.info_label.config(text=info_text)
    
    def new_student(self):
        """Abre el formulario para nuevo estudiante"""
        form = EstudianteForm(self.parent, "Nuevo Estudiante")
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def edit_student(self):
        """Edita el estudiante seleccionado"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione un estudiante para editar")
            return
        
        item = self.tree.item(selected[0])
        student_id = item['values'][0]
        
        # Buscar estudiante
        estudiante = None
        for est in self.estudiantes_data:
            if est.id == student_id:
                estudiante = est
                break
        
        if not estudiante:
            self.show_error("Error", "No se encontró el estudiante seleccionado")
            return
        
        form = EstudianteForm(self.parent, "Editar Estudiante", estudiante)
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def delete_student(self):
        """Elimina el estudiante seleccionado"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione un estudiante para eliminar")
            return
        
        item = self.tree.item(selected[0])
        student_id = item['values'][0]
        student_name = f"{item['values'][2]} {item['values'][3]}"
        
        if self.ask_confirmation(
            "Confirmar Eliminación",
            f"¿Está seguro que desea eliminar al estudiante:\n{student_name}?\n\nEsta acción no se puede deshacer."
        ):
            try:
                if self.controller.delete_student(student_id):
                    self.show_success("Éxito", "Estudiante eliminado correctamente")
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo eliminar el estudiante")
            except Exception as e:
                self.show_error("Error", f"Error al eliminar estudiante: {str(e)}")
    
    def search_students(self):
        """Busca estudiantes según los criterios"""
        documento = self.search_documento.get().strip()
        correo = self.search_correo.get().strip()
        apellido = self.search_apellido.get().strip()
        
        if not any([documento, correo, apellido]):
            self.show_warning("Advertencia", "Ingrese al menos un criterio de búsqueda")
            return
        
        try:
            results = []
            
            if documento:
                estudiante = self.controller.search_student_by_document(documento)
                if estudiante:
                    results.append(estudiante)
            
            if correo:
                estudiante = self.controller.search_student_by_email(correo)
                if estudiante and estudiante not in results:
                    results.append(estudiante)
            
            if apellido:
                estudiante = self.controller.search_student_by_lastname_binary(apellido)
                if estudiante and estudiante not in results:
                    results.append(estudiante)
            
            # Mostrar resultados
            self.show_search_results(results)
            
        except Exception as e:
            self.show_error("Error", f"Error en la búsqueda: {str(e)}")
    
    def show_search_results(self, results):
        """Muestra los resultados de búsqueda"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Mostrar resultados
        for estudiante in results:
            edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
            self.tree.insert('', tk.END, values=(
                estudiante.id,
                estudiante.documento,
                estudiante.nombres,
                estudiante.apellidos,
                estudiante.correo,
                estudiante.fecha_nacimiento,
                edad
            ))
        
        # Actualizar información
        self.info_label.config(text=f"Resultados de búsqueda: {len(results)} estudiante(s) encontrado(s)")
    
    def clear_search(self):
        """Limpia los campos de búsqueda y muestra todos los estudiantes"""
        self.search_documento.delete(0, tk.END)
        self.search_correo.delete(0, tk.END)
        self.search_apellido.delete(0, tk.END)
        self.refresh_data()
    
    def sort_by_lastname(self):
        """Ordena los estudiantes por apellido"""
        if not self.controller:
            return
        
        try:
            sorted_students = self.controller.get_students_sorted_by_lastname()
            
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Mostrar ordenados
            for estudiante in sorted_students:
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.tree.insert('', tk.END, values=(
                    estudiante.id,
                    estudiante.documento,
                    estudiante.nombres,
                    estudiante.apellidos,
                    estudiante.correo,
                    estudiante.fecha_nacimiento,
                    edad
                ))
            
            self.info_label.config(text=f"Estudiantes ordenados por apellido: {len(sorted_students)}")
            
        except Exception as e:
            self.show_error("Error", f"Error al ordenar: {str(e)}")
    
    def on_double_click(self, event):
        """Maneja el doble click en la tabla"""
        self.edit_student()
        self.update_info_label()