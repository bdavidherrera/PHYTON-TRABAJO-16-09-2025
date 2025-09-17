# src/views/cursos_view.py
import tkinter as tk
from tkinter import ttk
from src.views.base_view import BaseView
from src.views.forms.curso_form import CursoForm

class CursosView(BaseView):
    """Vista para gestión de cursos"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.cursos_data = []
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista de cursos"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título y botones
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(
            header_frame,
            text="Gestión de Cursos",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(side=tk.LEFT)
        
        # Botones de acción
        buttons_frame = ttk.Frame(header_frame)
        buttons_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            buttons_frame,
            text="➕ Nuevo",
            command=self.new_course
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="✏️ Editar",
            command=self.edit_course
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🗑️ Eliminar",
            command=self.delete_course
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
        
        # Búsqueda por código
        ttk.Label(search_content, text="Código:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_codigo = ttk.Entry(search_content, width=15)
        self.search_codigo.grid(row=0, column=1, padx=(0, 10))
        
        # Búsqueda por nombre
        ttk.Label(search_content, text="Nombre:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.search_nombre = ttk.Entry(search_content, width=20)
        self.search_nombre.grid(row=0, column=3, padx=(0, 10))
        
        # Filtro por créditos
        ttk.Label(search_content, text="Créditos:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.search_creditos = ttk.Combobox(search_content, width=10, values=['', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'])
        self.search_creditos.grid(row=0, column=5, padx=(0, 10))
        
        # Botones de búsqueda
        ttk.Button(
            search_content,
            text="🔍 Buscar",
            command=self.search_courses
        ).grid(row=0, column=6, padx=(0, 5))
        
        ttk.Button(
            search_content,
            text="🔄 Limpiar",
            command=self.clear_search
        ).grid(row=0, column=7)
        
        # Tabla de cursos
        table_frame = ttk.LabelFrame(main_frame, text="Lista de Cursos")
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear Treeview
        columns = ('Código', 'Nombre', 'Créditos', 'Docente', 'Estudiantes')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        self.tree.heading('Código', text='Código')
        self.tree.heading('Nombre', text='Nombre del Curso')
        self.tree.heading('Créditos', text='Créditos')
        self.tree.heading('Docente', text='Docente')
        self.tree.heading('Estudiantes', text='# Estudiantes')
        
        # Configurar ancho de columnas
        self.tree.column('Código', width=100)
        self.tree.column('Nombre', width=250)
        self.tree.column('Créditos', width=80)
        self.tree.column('Docente', width=200)
        self.tree.column('Estudiantes', width=100)
        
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
            text="Total de cursos: 0 | Seleccione un curso para ver más detalles"
        )
        self.info_label.pack(side=tk.LEFT)
        
        # Estadísticas adicionales
        stats_frame = ttk.Frame(info_content)
        stats_frame.pack(side=tk.RIGHT)
        
        self.stats_label = ttk.Label(
            stats_frame,
            text="Total créditos: 0"
        )
        self.stats_label.pack()
    
    def refresh_data(self):
        """Actualiza la tabla con los datos más recientes"""
        if not self.controller:
            return
        
        try:
            # Obtener cursos del controlador
            self.cursos_data = self.controller.get_all_courses()
            
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Llenar tabla
            total_creditos = 0
            for curso in self.cursos_data:
                # Obtener número de estudiantes inscritos
                num_estudiantes = self.controller.get_students_count_by_course(curso.codigo)
                
                self.tree.insert('', tk.END, values=(
                    curso.codigo,
                    curso.nombre,
                    curso.creditos,
                    curso.docente,
                    num_estudiantes
                ))
                
                total_creditos += curso.creditos
            
            # Actualizar información
            self.update_info_label(total_creditos)
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar cursos: {str(e)}")
    
    def update_info_label(self, total_creditos=0):
        """Actualiza la etiqueta de información"""
        total = len(self.cursos_data)
        selected = self.tree.selection()
        
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            info_text = f"Total: {total} | Seleccionado: {values[0]} - {values[1]}"
        else:
            info_text = f"Total de cursos: {total} | Seleccione un curso para ver más detalles"
        
        self.info_label.config(text=info_text)
        self.stats_label.config(text=f"Total créditos: {total_creditos}")
    
    def new_course(self):
        """Abre el formulario para nuevo curso"""
        form = CursoForm(self.parent, "Nuevo Curso")
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def edit_course(self):
        """Edita el curso seleccionado"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione un curso para editar")
            return
        
        item = self.tree.item(selected[0])
        course_code = item['values'][0]
        
        # Buscar curso
        curso = None
        for c in self.cursos_data:
            if c.codigo == course_code:
                curso = c
                break
        
        if not curso:
            self.show_error("Error", "No se encontró el curso seleccionado")
            return
        
        form = CursoForm(self.parent, "Editar Curso", curso)
        form.set_controller(self.controller)
        
        if form.show():
            self.refresh_data()
    
    def delete_course(self):
        """Elimina el curso seleccionado"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione un curso para eliminar")
            return
        
        item = self.tree.item(selected[0])
        course_code = item['values'][0]
        course_name = item['values'][1]
        num_students = item['values'][4]
        
        if int(num_students) > 0:
            self.show_warning(
                "No se puede eliminar",
                f"El curso '{course_name}' tiene {num_students} estudiante(s) inscrito(s).\n\nPrimero debe eliminar las inscripciones y matrículas asociadas."
            )
            return
        
        if self.ask_confirmation(
            "Confirmar Eliminación",
            f"¿Está seguro que desea eliminar el curso:\n{course_code} - {course_name}?\n\nEsta acción no se puede deshacer."
        ):
            try:
                if self.controller.delete_course(course_code):
                    self.show_success("Éxito", "Curso eliminado correctamente")
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo eliminar el curso")
            except Exception as e:
                self.show_error("Error", f"Error al eliminar curso: {str(e)}")
    
    def search_courses(self):
        """Busca cursos según los criterios"""
        codigo = self.search_codigo.get().strip()
        nombre = self.search_nombre.get().strip()
        creditos = self.search_creditos.get().strip()
        
        if not any([codigo, nombre, creditos]):
            self.show_warning("Advertencia", "Ingrese al menos un criterio de búsqueda")
            return
        
        try:
            results = []
            
            for curso in self.cursos_data:
                match = True
                
                if codigo and codigo.lower() not in curso.codigo.lower():
                    match = False
                
                if nombre and nombre.lower() not in curso.nombre.lower():
                    match = False
                
                if creditos and str(curso.creditos) != creditos:
                    match = False
                
                if match:
                    results.append(curso)
            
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
        total_creditos = 0
        for curso in results:
            num_estudiantes = self.controller.get_students_count_by_course(curso.codigo)
            
            self.tree.insert('', tk.END, values=(
                curso.codigo,
                curso.nombre,
                curso.creditos,
                curso.docente,
                num_estudiantes
            ))
            
            total_creditos += curso.creditos
        
        # Actualizar información
        self.info_label.config(text=f"Resultados de búsqueda: {len(results)} curso(s) encontrado(s)")
        self.stats_label.config(text=f"Total créditos: {total_creditos}")
    
    def clear_search(self):
        """Limpia los campos de búsqueda y muestra todos los cursos"""
        self.search_codigo.delete(0, tk.END)
        self.search_nombre.delete(0, tk.END)
        self.search_creditos.set('')
        self.refresh_data()
    
    def on_double_click(self, event):
        """Maneja el doble click en la tabla"""
        self.edit_course()
        self.update_info_label()