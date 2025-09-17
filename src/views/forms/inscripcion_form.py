# src/views/forms/inscripcion_form.py
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from src.views.base_view import BaseView

class InscripcionForm(BaseView):
    """Formulario para crear/editar inscripciones"""
    
    def __init__(self, parent, title, inscripcion=None):
        super().__init__(parent)
        self.title = title
        self.inscripcion = inscripcion
        self.result = False
        self.estudiantes = []
        self.cursos = []
        self.create_window()
    
    def create_window(self):
        """Crea la ventana del formulario"""
        self.window = tk.Toplevel(self.parent)
        self.window.title(self.title)
        self.window.geometry("600x500")
        self.center_window(self.window, 600, 500)
        self.window.transient(self.parent)
        self.window.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del formulario"""
        # Frame principal
        main_frame = ttk.Frame(self.window)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text=self.title,
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(0, 20))
        
        # Frame del formulario
        form_frame = ttk.LabelFrame(main_frame, text="Información de la Inscripción")
        form_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Grid del formulario
        form_grid = ttk.Frame(form_frame)
        form_grid.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Campos del formulario
        row = 0
        
        # Estudiante
        ttk.Label(form_grid, text="Estudiante *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.estudiante_var = tk.StringVar()
        self.estudiante_combo = ttk.Combobox(
            form_grid, 
            textvariable=self.estudiante_var, 
            width=40,
            state="readonly"
        )
        self.estudiante_combo.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        self.estudiante_combo.bind('<<ComboboxSelected>>', self.on_student_selected)
        row += 1
        
        # Información del estudiante seleccionado
        self.student_info_label = ttk.Label(
            form_grid,
            text="Seleccione un estudiante para ver su información",
            font=('Arial', 8),
            foreground='gray'
        )
        self.student_info_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 10), padx=(10, 0))
        row += 1
        
        # Curso
        ttk.Label(form_grid, text="Curso *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.curso_var = tk.StringVar()
        self.curso_combo = ttk.Combobox(
            form_grid, 
            textvariable=self.curso_var, 
            width=40,
            state="readonly"
        )
        self.curso_combo.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        self.curso_combo.bind('<<ComboboxSelected>>', self.on_course_selected)
        row += 1
        
        # Información del curso seleccionado
        self.course_info_label = ttk.Label(
            form_grid,
            text="Seleccione un curso para ver su información",
            font=('Arial', 8),
            foreground='gray'
        )
        self.course_info_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 10), padx=(10, 0))
        row += 1
        
        # Fecha de inscripción
        ttk.Label(form_grid, text="Fecha Inscripción *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        fecha_frame = ttk.Frame(form_grid)
        fecha_frame.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        self.fecha_var = tk.StringVar()
        self.fecha_entry = ttk.Entry(fecha_frame, textvariable=self.fecha_var, width=15)
        self.fecha_entry.pack(side=tk.LEFT)
        
        ttk.Label(fecha_frame, text="(YYYY-MM-DD)").pack(side=tk.LEFT, padx=(5, 0))
        
        # Botón para fecha actual
        ttk.Button(
            fecha_frame,
            text="Hoy",
            command=self.set_today_date,
            width=8
        ).pack(side=tk.LEFT, padx=(10, 0))
        row += 1
        
        # Frame de validación de créditos
        credits_frame = ttk.LabelFrame(form_grid, text="Validación de Créditos")
        credits_frame.grid(row=row, column=0, columnspan=2, sticky="ew", pady=(20, 10))
        form_grid.grid_columnconfigure(1, weight=1)
        
        credits_content = ttk.Frame(credits_frame)
        credits_content.pack(fill=tk.X, padx=10, pady=10)
        
        self.credits_info_label = ttk.Label(
            credits_content,
            text="Seleccione estudiante y curso para validar créditos",
            font=('Arial', 9),
            foreground='blue'
        )
        self.credits_info_label.pack()
        
        # Nota informativa
        info_label = ttk.Label(
            form_grid,
            text="* Campos obligatorios\nLímite máximo: 20 créditos por estudiante",
            font=('Arial', 8),
            foreground='gray'
        )
        info_label.grid(row=row+1, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        
        # Frame de botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X)
        
        ttk.Button(
            buttons_frame,
            text="Cancelar",
            command=self.cancel
        ).pack(side=tk.RIGHT, padx=(10, 0))
        
        ttk.Button(
            buttons_frame,
            text="Guardar",
            command=self.save
        ).pack(side=tk.RIGHT)
        
        # Cargar datos iniciales
        self.load_initial_data()
        
        # Cargar datos si es edición
        if self.inscripcion:
            self.load_inscription_data()
        else:
            # Establecer fecha actual por defecto
            self.set_today_date()
        
        # Focus inicial
        self.estudiante_combo.focus()
    
    def load_initial_data(self):
        """Carga los datos iniciales (estudiantes y cursos)"""
        if not self.controller:
            return
        
        try:
            # Cargar estudiantes
            self.estudiantes = self.controller.get_all_students()
            estudiantes_values = [f"{e.nombres} {e.apellidos} ({e.documento})" for e in self.estudiantes]
            self.estudiante_combo['values'] = estudiantes_values
            
            # Cargar cursos
            self.cursos = self.controller.get_all_courses()
            cursos_values = [f"{c.codigo} - {c.nombre} ({c.creditos} créditos)" for c in self.cursos]
            self.curso_combo['values'] = cursos_values
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar datos: {str(e)}")
    
    def load_inscription_data(self):
        """Carga los datos de la inscripción para edición"""
        try:
            # Buscar estudiante
            estudiante = self.controller.get_student_by_id(self.inscripcion.estudiante_id)
            if estudiante:
                student_text = f"{estudiante.nombres} {estudiante.apellidos} ({estudiante.documento})"
                self.estudiante_var.set(student_text)
                self.on_student_selected()
            
            # Buscar curso
            curso = self.controller.get_course_by_code(self.inscripcion.curso_codigo)
            if curso:
                course_text = f"{curso.codigo} - {curso.nombre} ({curso.creditos} créditos)"
                self.curso_var.set(course_text)
                self.on_course_selected()
            
            # Establecer fecha
            self.fecha_var.set(self.inscripcion.fecha_inscripcion)
            
        except Exception as e:
            self.show_error("Error", f"Error al cargar datos de inscripción: {str(e)}")
    
    def set_today_date(self):
        """Establece la fecha actual"""
        today = datetime.now().strftime('%Y-%m-%d')
        self.fecha_var.set(today)
    
    def on_student_selected(self, event=None):
        """Maneja la selección de estudiante"""
        try:
            selected_text = self.estudiante_var.get()
            if not selected_text:
                return
            
            # Extraer documento del texto seleccionado
            documento = selected_text.split('(')[-1].split(')')[0]
            
            # Buscar estudiante
            estudiante = None
            for e in self.estudiantes:
                if e.documento == documento:
                    estudiante = e
                    break
            
            if estudiante:
                # Mostrar información del estudiante
                edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                self.student_info_label.config(
                    text=f"Correo: {estudiante.correo} | Edad: {edad} años",
                    foreground='blue'
                )
                
                # Actualizar validación de créditos
                self.update_credits_validation()
            
        except Exception as e:
            print(f"Error al seleccionar estudiante: {e}")
    
    def on_course_selected(self, event=None):
        """Maneja la selección de curso"""
        try:
            selected_text = self.curso_var.get()
            if not selected_text:
                return
            
            # Extraer código del curso
            codigo = selected_text.split(' - ')[0]
            
            # Buscar curso
            curso = None
            for c in self.cursos:
                if c.codigo == codigo:
                    curso = c
                    break
            
            if curso:
                # Mostrar información del curso
                self.course_info_label.config(
                    text=f"Docente: {curso.docente} | Créditos: {curso.creditos}",
                    foreground='blue'
                )
                
                # Actualizar validación de créditos
                self.update_credits_validation()
            
        except Exception as e:
            print(f"Error al seleccionar curso: {e}")
    
    def update_credits_validation(self):
        """Actualiza la validación de créditos"""
        try:
            student_text = self.estudiante_var.get()
            course_text = self.curso_var.get()
            
            if not student_text or not course_text:
                self.credits_info_label.config(
                    text="Seleccione estudiante y curso para validar créditos",
                    foreground='blue'
                )
                return
            
            # Obtener estudiante y curso
            documento = student_text.split('(')[-1].split(')')[0]
            codigo_curso = course_text.split(' - ')[0]
            
            estudiante = None
            for e in self.estudiantes:
                if e.documento == documento:
                    estudiante = e
                    break
            
            curso = None
            for c in self.cursos:
                if c.codigo == codigo_curso:
                    curso = c
                    break
            
            if estudiante and curso:
                # Verificar si puede inscribirse
                puede, mensaje = self.controller.can_enroll_in_course(
                    estudiante.id, 
                    curso.codigo, 
                    20  # Límite actualizado a 20 créditos
                )
                
                if puede:
                    creditos_actuales = self.controller.get_student_enrolled_credits(estudiante.id)
                    creditos_disponibles = 20 - creditos_actuales
                    
                    self.credits_info_label.config(
                        text=f"✓ Puede inscribirse | Créditos actuales: {creditos_actuales}/20 | Disponibles: {creditos_disponibles}",
                        foreground='green'
                    )
                else:
                    self.credits_info_label.config(
                        text=f"✗ {mensaje}",
                        foreground='red'
                    )
            
        except Exception as e:
            self.credits_info_label.config(
                text=f"Error al validar créditos: {str(e)}",
                foreground='red'
            )
    
    def validate_form(self):
        """Valida todo el formulario"""
        errors = []
        
        # Estudiante
        if not self.estudiante_var.get():
            errors.append("Debe seleccionar un estudiante")
        
        # Curso
        if not self.curso_var.get():
            errors.append("Debe seleccionar un curso")
        
        # Fecha
        fecha = self.fecha_var.get().strip()
        if not fecha:
            errors.append("La fecha de inscripción es obligatoria")
        else:
            try:
                datetime.strptime(fecha, '%Y-%m-%d')
            except ValueError:
                errors.append("La fecha debe estar en formato YYYY-MM-DD")
        
        # Validación de créditos (solo para nuevas inscripciones)
        if not self.inscripcion and self.estudiante_var.get() and self.curso_var.get():
            try:
                # Obtener IDs
                documento = self.estudiante_var.get().split('(')[-1].split(')')[0]
                codigo_curso = self.curso_var.get().split(' - ')[0]
                
                estudiante = None
                for e in self.estudiantes:
                    if e.documento == documento:
                        estudiante = e
                        break
                
                if estudiante:
                    puede, mensaje = self.controller.can_enroll_in_course(estudiante.id, codigo_curso, 20)
                    if not puede:
                        errors.append(mensaje)
            except:
                errors.append("Error al validar límite de créditos")
        
        return errors
    
    def save(self):
        """Guarda la inscripción"""
        # Validar formulario
        errors = self.validate_form()
        if errors:
            error_msg = "Por favor corrija los siguientes errores:\n\n" + "\n".join(f"• {error}" for error in errors)
            self.show_error("Errores de Validación", error_msg)
            return
        
        try:
            # Obtener IDs
            documento = self.estudiante_var.get().split('(')[-1].split(')')[0]
            codigo_curso = self.curso_var.get().split(' - ')[0]
            
            # Buscar estudiante
            estudiante = None
            for e in self.estudiantes:
                if e.documento == documento:
                    estudiante = e
                    break
            
            if not estudiante:
                self.show_error("Error", "No se encontró el estudiante seleccionado")
                return
            
            # Preparar datos
            inscription_data = {
                'estudiante_id': estudiante.id,
                'curso_codigo': codigo_curso,
                'fecha_inscripcion': self.fecha_var.get().strip()
            }
            
            # Guardar según si es nuevo o edición
            if self.inscripcion:
                # Editar
                success = self.controller.update_inscription(self.inscripcion.id, inscription_data)
                message = "Inscripción actualizada correctamente"
            else:
                # Crear nueva
                success = self.controller.create_inscription(inscription_data)
                message = "Inscripción creada correctamente"
            
            if success:
                self.show_success("Éxito", message)
                self.result = True
                self.window.destroy()
            else:
                self.show_error("Error", "No se pudo guardar la inscripción")
                
        except Exception as e:
            self.show_error("Error", f"Error al guardar: {str(e)}")
    
    def cancel(self):
        """Cancela la operación"""
        self.result = False
        self.window.destroy()
    
    def show(self):
        """Muestra el formulario y retorna el resultado"""
        self.window.wait_window()
        return self.result