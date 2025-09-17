# src/views/matriculas_view.py
import tkinter as tk
from tkinter import ttk
from src.views.base_view import BaseView

class MatriculasView(BaseView):
    """Vista para gestión de matrículas y notas"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.matriculas_data = []
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets de la vista de matrículas"""
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título y botones
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = ttk.Label(
            header_frame,
            text="Gestión de Matrículas y Notas",
            font=('Arial', 14, 'bold')
        )
        title_label.pack(side=tk.LEFT)
        
        # Botones de acción
        buttons_frame = ttk.Frame(header_frame)
        buttons_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            buttons_frame,
            text="📝 Asignar Nota",
            command=self.assign_grade
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="✏️ Editar Nota",
            command=self.edit_grade
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            buttons_frame,
            text="🗑️ Eliminar",
            command=self.delete_matricula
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
        
        # Filtro por estado de nota
        ttk.Label(filter_content, text="Estado:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.filter_estado = ttk.Combobox(
            filter_content, 
            width=15, 
            values=['Todos', 'Con Nota', 'Sin Nota', 'Aprobados', 'Reprobados'],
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
        
        # Tabla de matrículas
        table_frame = ttk.LabelFrame(main_frame, text="Lista de Matrículas")
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear Treeview
        columns = ('ID', 'Estudiante', 'Documento', 'Curso', 'Créditos', 'Fecha', 'Nota', 'Estado')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=12)
        
        # Configurar columnas
        self.tree.heading('ID', text='ID')
        self.tree.heading('Estudiante', text='Estudiante')
        self.tree.heading('Documento', text='Documento')
        self.tree.heading('Curso', text='Curso')
        self.tree.heading('Créditos', text='Créditos')
        self.tree.heading('Fecha', text='Fecha Matrícula')
        self.tree.heading('Nota', text='Nota')
        self.tree.heading('Estado', text='Estado')
        
        # Configurar ancho de columnas
        self.tree.column('ID', width=60)
        self.tree.column('Estudiante', width=150)
        self.tree.column('Documento', width=100)
        self.tree.column('Curso', width=180)
        self.tree.column('Créditos', width=70)
        self.tree.column('Fecha', width=100)
        self.tree.column('Nota', width=60)
        self.tree.column('Estado', width=100)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Empaquetar
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X, padx=10)
        
        # Bind eventos
        self.tree.bind('<Double-1>', self.on_double_click)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        # Frame de información y estadísticas
        info_frame = ttk.LabelFrame(main_frame, text="Información y Estadísticas")
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        info_content = ttk.Frame(info_frame)
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        # Información general
        self.info_label = ttk.Label(
            info_content,
            text="Total matrículas: 0 | Con nota: 0 | Sin nota: 0"
        )
        self.info_label.pack(side=tk.LEFT)
        
        # Estadísticas de notas
        self.stats_label = ttk.Label(
            info_content,
            text="Aprobados: 0 | Reprobados: 0 | Promedio: 0.0"
        )
        self.stats_label.pack(side=tk.RIGHT)
    
    def refresh_data(self):
        """Actualiza la tabla con los datos más recientes"""
        if not self.controller:
            return
        
        try:
            # Obtener datos del controlador
            self.matriculas_data = self.controller.get_all_matriculas_with_details()
            
            # Actualizar comboboxes de filtros
            self.update_filter_comboboxes()
            
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Llenar tabla
            for matricula_data in self.matriculas_data:
                matricula, inscripcion, estudiante, curso = matricula_data
                
                # Determinar estado
                if matricula.nota is None:
                    nota_text = "Sin nota"
                    estado = "Pendiente"
                else:
                    nota_text = f"{matricula.nota:.1f}"
                    estado = "Aprobado" if matricula.nota >= 3.0 else "Reprobado"
                
                # Configurar colores según el estado
                item_id = self.tree.insert('', tk.END, values=(
                    matricula.id,
                    f"{estudiante.nombres} {estudiante.apellidos}",
                    estudiante.documento,
                    f"{curso.codigo} - {curso.nombre}",
                    curso.creditos,
                    matricula.fecha_matricula,
                    nota_text,
                    estado
                ))
                
                # Aplicar colores
                if estado == "Aprobado":
                    self.tree.set(item_id, 'Estado', '✓ Aprobado')
                elif estado == "Reprobado":
                    self.tree.set(item_id, 'Estado', '✗ Reprobado')
                else:
                    self.tree.set(item_id, 'Estado', '⏳ Pendiente')
            
            # Actualizar información
            self.update_info_label()
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar matrículas: {str(e)}")
    
    def update_filter_comboboxes(self):
        """Actualiza los comboboxes de filtros"""
        try:
            # Obtener estudiantes y cursos únicos de las matrículas
            estudiantes_set = set()
            cursos_set = set()
            
            for matricula_data in self.matriculas_data:
                matricula, inscripcion, estudiante, curso = matricula_data
                estudiantes_set.add(f"{estudiante.nombres} {estudiante.apellidos}")
                cursos_set.add(f"{curso.codigo} - {curso.nombre}")
            
            # Actualizar comboboxes
            estudiantes_values = ['Todos'] + sorted(list(estudiantes_set))
            self.filter_estudiante['values'] = estudiantes_values
            if not self.filter_estudiante.get():
                self.filter_estudiante.set('Todos')
            
            cursos_values = ['Todos'] + sorted(list(cursos_set))
            self.filter_curso['values'] = cursos_values
            if not self.filter_curso.get():
                self.filter_curso.set('Todos')
                
        except Exception as e:
            print(f"Error actualizando filtros: {e}")
    
    def update_info_label(self):
        """Actualiza las etiquetas de información"""
        total = len(self.matriculas_data)
        con_nota = sum(1 for m, _, _, _ in self.matriculas_data if m.nota is not None)
        sin_nota = total - con_nota
        
        # Estadísticas de notas
        aprobados = sum(1 for m, _, _, _ in self.matriculas_data if m.nota is not None and m.nota >= 3.0)
        reprobados = sum(1 for m, _, _, _ in self.matriculas_data if m.nota is not None and m.nota < 3.0)
        
        # Promedio general
        notas = [m.nota for m, _, _, _ in self.matriculas_data if m.nota is not None]
        promedio = sum(notas) / len(notas) if notas else 0.0
        
        # Actualizar etiquetas
        self.info_label.config(
            text=f"Total matrículas: {total} | Con nota: {con_nota} | Sin nota: {sin_nota}"
        )
        
        self.stats_label.config(
            text=f"Aprobados: {aprobados} | Reprobados: {reprobados} | Promedio: {promedio:.2f}"
        )
    
    def assign_grade(self):
        """Asigna nota a la matrícula seleccionada"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione una matrícula para asignar nota")
            return
        
        item = self.tree.item(selected[0])
        matricula_id = item['values'][0]
        student_name = item['values'][1]
        course_name = item['values'][3]
        current_note = item['values'][6]
        
        if current_note != "Sin nota":
            if not self.ask_confirmation(
                "Nota Existente",
                f"La matrícula ya tiene una nota asignada ({current_note}).\n¿Desea modificarla?"
            ):
                return
        
        # Mostrar diálogo para ingresar nota
        self.show_grade_dialog(matricula_id, student_name, course_name, current_note)
    
    def edit_grade(self):
        """Edita la nota de la matrícula seleccionada"""
        self.assign_grade()  # Misma funcionalidad
    
    def show_grade_dialog(self, matricula_id, student_name, course_name, current_note):
        """Muestra el diálogo para asignar/editar nota"""
        # Crear ventana de diálogo
        dialog = tk.Toplevel(self.parent)
        dialog.title("Asignar/Editar Nota")
        dialog.geometry("400x300")
        self.center_window(dialog, 400, 300)
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # Frame principal
        main_frame = ttk.Frame(dialog)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Información
        info_frame = ttk.LabelFrame(main_frame, text="Información de la Matrícula")
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        info_content = ttk.Frame(info_frame)
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(info_content, text="Estudiante:", font=('Arial', 9, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Label(info_content, text=student_name).grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        ttk.Label(info_content, text="Curso:", font=('Arial', 9, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Label(info_content, text=course_name).grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        if current_note != "Sin nota":
            ttk.Label(info_content, text="Nota actual:", font=('Arial', 9, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=2)
            ttk.Label(info_content, text=current_note).grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Frame de nota
        note_frame = ttk.LabelFrame(main_frame, text="Nueva Nota")
        note_frame.pack(fill=tk.X, pady=(0, 20))
        
        note_content = ttk.Frame(note_frame)
        note_content.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(note_content, text="Nota (0.0 - 5.0):").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        note_var = tk.StringVar()
        note_spinbox = ttk.Spinbox(
            note_content,
            from_=0.0,
            to=5.0,
            increment=0.1,
            textvariable=note_var,
            width=10,
            format="%.1f"
        )
        note_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=5)
        
        # Establecer nota actual si existe
        if current_note != "Sin nota":
            try:
                note_var.set(current_note)
            except:
                pass
        
        # Información de escala
        scale_info = ttk.Label(
            note_content,
            text="Escala: 0.0-2.9 (Reprobado) | 3.0-5.0 (Aprobado)",
            font=('Arial', 8),
            foreground='gray'
        )
        scale_info.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        
        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X)
        
        def save_grade():
            try:
                nota = float(note_var.get())
                if nota < 0.0 or nota > 5.0:
                    self.show_error("Error", "La nota debe estar entre 0.0 y 5.0")
                    return
                
                if self.controller.assign_grade(matricula_id, nota):
                    self.show_success("Éxito", "Nota asignada correctamente")
                    dialog.destroy()
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo asignar la nota")
                    
            except ValueError:
                self.show_error("Error", "Ingrese una nota válida")
            except Exception as e:
                self.show_error("Error", f"Error al asignar nota: {str(e)}")
        
        def cancel():
            dialog.destroy()
        
        ttk.Button(buttons_frame, text="Cancelar", command=cancel).pack(side=tk.RIGHT, padx=(10, 0))
        ttk.Button(buttons_frame, text="Guardar", command=save_grade).pack(side=tk.RIGHT)
        
        # Focus en el spinbox
        note_spinbox.focus()
    
    def delete_matricula(self):
        """Elimina la matrícula seleccionada"""
        selected = self.tree.selection()
        if not selected:
            self.show_warning("Advertencia", "Seleccione una matrícula para eliminar")
            return
        
        item = self.tree.item(selected[0])
        matricula_id = item['values'][0]
        student_name = item['values'][1]
        course_name = item['values'][3]
        
        if self.ask_confirmation(
            "Confirmar Eliminación",
            f"¿Está seguro que desea eliminar la matrícula:\n{student_name} en {course_name}?\n\nEsta acción no se puede deshacer."
        ):
            try:
                if self.controller.delete_matricula(matricula_id):
                    self.show_success("Éxito", "Matrícula eliminada correctamente")
                    self.refresh_data()
                else:
                    self.show_error("Error", "No se pudo eliminar la matrícula")
            except Exception as e:
                self.show_error("Error", f"Error al eliminar matrícula: {str(e)}")
    
    def apply_filters(self):
        """Aplica los filtros seleccionados"""
        try:
            estudiante_filter = self.filter_estudiante.get()
            curso_filter = self.filter_curso.get()
            estado_filter = self.filter_estado.get()
            
            # Filtrar datos
            filtered_data = []
            
            for matricula_data in self.matriculas_data:
                matricula, inscripcion, estudiante, curso = matricula_data
                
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
                    if estado_filter == 'Con Nota' and matricula.nota is None:
                        continue
                    elif estado_filter == 'Sin Nota' and matricula.nota is not None:
                        continue
                    elif estado_filter == 'Aprobados' and (matricula.nota is None or matricula.nota < 3.0):
                        continue
                    elif estado_filter == 'Reprobados' and (matricula.nota is None or matricula.nota >= 3.0):
                        continue
                
                filtered_data.append(matricula_data)
            
            # Mostrar resultados filtrados
            self.show_filtered_results(filtered_data)
            
        except Exception as e:
            self.show_error("Error", f"Error al aplicar filtros: {str(e)}")
    
    def show_filtered_results(self, filtered_data):
        """Muestra los resultados filtrados"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Mostrar resultados filtrados
        for matricula_data in filtered_data:
            matricula, inscripcion, estudiante, curso = matricula_data
            
            # Determinar estado
            if matricula.nota is None:
                nota_text = "Sin nota"
                estado = "Pendiente"
            else:
                nota_text = f"{matricula.nota:.1f}"
                estado = "Aprobado" if matricula.nota >= 3.0 else "Reprobado"
            
            # Insertar en tabla
            item_id = self.tree.insert('', tk.END, values=(
                matricula.id,
                f"{estudiante.nombres} {estudiante.apellidos}",
                estudiante.documento,
                f"{curso.codigo} - {curso.nombre}",
                curso.creditos,
                matricula.fecha_matricula,
                nota_text,
                estado
            ))
            
            # Aplicar colores
            if estado == "Aprobado":
                self.tree.set(item_id, 'Estado', '✓ Aprobado')
            elif estado == "Reprobado":
                self.tree.set(item_id, 'Estado', '✗ Reprobado')
            else:
                self.tree.set(item_id, 'Estado', '⏳ Pendiente')
        
        # Actualizar información para resultados filtrados
        total = len(filtered_data)
        con_nota = sum(1 for m, _, _, _ in filtered_data if m.nota is not None)
        sin_nota = total - con_nota
        
        aprobados = sum(1 for m, _, _, _ in filtered_data if m.nota is not None and m.nota >= 3.0)
        reprobados = sum(1 for m, _, _, _ in filtered_data if m.nota is not None and m.nota < 3.0)
        
        notas = [m.nota for m, _, _, _ in filtered_data if m.nota is not None]
        promedio = sum(notas) / len(notas) if notas else 0.0
        
        self.info_label.config(
            text=f"Resultados filtrados: {total} | Con nota: {con_nota} | Sin nota: {sin_nota}"
        )
        
        self.stats_label.config(
            text=f"Aprobados: {aprobados} | Reprobados: {reprobados} | Promedio: {promedio:.2f}"
        )
    
    def clear_filters(self):
        """Limpia los filtros y muestra todas las matrículas"""
        self.filter_estudiante.set('Todos')
        self.filter_curso.set('Todos')
        self.filter_estado.set('Todos')
        self.refresh_data()
    
    def on_double_click(self, event):
        """Maneja el doble click en la tabla"""
        self.assign_grade()
    
    def on_select(self, event):
        """Maneja la selección en la tabla"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            # Aquí podrías mostrar información adicional del elemento seleccionado
            pass