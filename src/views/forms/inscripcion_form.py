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
        self.window = None
        
        # Debug: Verificar que el controlador esté disponible
        print(f"Inicializando formulario de inscripción")
        print(f"Controlador disponible: {self.controller is not None}")
        if self.controller:
            print(f"Tipo de controlador: {type(self.controller)}")
        
        self.create_window()
    
    def create_window(self):
        """Crea la ventana del formulario"""
        self.window = tk.Toplevel(self.parent)
        self.window.title(self.title)
        self.window.geometry("600x500")
        self.center_window(self.window, 600, 500)
        self.window.transient(self.parent)
        self.window.grab_set()
        
        # Configurar evento de cierre
        self.window.protocol("WM_DELETE_WINDOW", self.cancel)
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del formulario"""
        if not self.window:
            return
            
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
        
        # Variables del formulario
        self.estudiante_var = tk.StringVar()
        self.curso_var = tk.StringVar()
        self.fecha_var = tk.StringVar()
        
        # Campos del formulario
        row = 0
        
        # Estudiante
        ttk.Label(form_grid, text="Estudiante *:").grid(row=row, column=0, sticky=tk.W, pady=5)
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
        if hasattr(self, 'estudiante_combo') and self.estudiante_combo:
            self.estudiante_combo.focus()
    
    def set_controller(self, controller):
        """Establece el controlador manualmente"""
        self.controller = controller
        print(f"Controlador establecido: {controller is not None}")
        if controller:
            print(f"Recargando datos con nuevo controlador...")
            self.load_initial_data()
    
    def load_initial_data(self):
        """Carga los datos iniciales (estudiantes y cursos)"""
        if not self.controller:
            print("Error: No hay controlador disponible")
            return
        
        try:
            print("Cargando datos iniciales...")
            
            # Cargar estudiantes
            try:
                estudiantes = self.controller.get_all_students()
                print(f"Estudiantes obtenidos: {len(estudiantes) if estudiantes else 0}")
                
                if estudiantes and len(estudiantes) > 0:
                    self.estudiantes = estudiantes
                    estudiantes_values = []
                    
                    for e in estudiantes:
                        if e and hasattr(e, 'nombres') and hasattr(e, 'apellidos') and hasattr(e, 'documento'):
                            estudiantes_values.append(f"{e.nombres} {e.apellidos} ({e.documento})")
                    
                    self.estudiante_combo['values'] = tuple(estudiantes_values)
                    print(f"Combo estudiantes configurado con {len(estudiantes_values)} opciones")
                else:
                    self.estudiantes = []
                    self.estudiante_combo['values'] = ()
                    print("No se encontraron estudiantes")
                    
            except Exception as e:
                print(f"Error al cargar estudiantes: {e}")
                self.estudiantes = []
                self.estudiante_combo['values'] = ()
            
            # Cargar cursos
            try:
                cursos = self.controller.get_all_courses()
                print(f"Cursos obtenidos: {len(cursos) if cursos else 0}")
                
                if cursos and len(cursos) > 0:
                    self.cursos = cursos
                    cursos_values = []
                    
                    for c in cursos:
                        if c and hasattr(c, 'codigo') and hasattr(c, 'nombre') and hasattr(c, 'creditos'):
                            cursos_values.append(f"{c.codigo} - {c.nombre} ({c.creditos} créditos)")
                    
                    self.curso_combo['values'] = tuple(cursos_values)
                    print(f"Combo cursos configurado con {len(cursos_values)} opciones")
                else:
                    self.cursos = []
                    self.curso_combo['values'] = ()
                    print("No se encontraron cursos")
                    
            except Exception as e:
                print(f"Error al cargar cursos: {e}")
                self.cursos = []
                self.curso_combo['values'] = ()
                
            # Forzar actualización de los widgets
            self.estudiante_combo.update()
            self.curso_combo.update()
            print("Datos iniciales cargados completamente")
                
        except Exception as e:
            print(f"Error general al cargar datos: {e}")
            self.show_error("Error", f"Error al cargar datos: {str(e)}")
    
    def load_inscription_data(self):
        """Carga los datos de la inscripción para edición"""
        if not self.inscripcion or not self.controller:
            return
            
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
            if hasattr(self.inscripcion, 'fecha_inscripcion'):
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
            if not selected_text or not self.controller:
                return
            
            # Extraer documento del texto seleccionado
            if '(' not in selected_text or ')' not in selected_text:
                return
                
            documento = selected_text.split('(')[-1].split(')')[0]
            
            # Buscar estudiante
            estudiante = None
            for e in self.estudiantes:
                if e and hasattr(e, 'documento') and e.documento == documento:
                    estudiante = e
                    break
            
            if estudiante:
                # Mostrar información del estudiante
                try:
                    edad = self.controller.calculate_age(estudiante.fecha_nacimiento)
                    self.student_info_label.config(
                        text=f"Correo: {estudiante.correo} | Edad: {edad} años",
                        foreground='blue'
                    )
                except:
                    self.student_info_label.config(
                        text=f"Correo: {estudiante.correo}",
                        foreground='blue'
                    )
                
                # Actualizar validación de créditos
                self.update_credits_validation()
            
        except Exception as e:
            print(f"Error al seleccionar estudiante: {e}")
            self.student_info_label.config(
                text="Error al cargar información del estudiante",
                foreground='red'
            )
    
    def on_course_selected(self, event=None):
        """Maneja la selección de curso"""
        try:
            selected_text = self.curso_var.get()
            if not selected_text:
                return
            
            # Extraer código del curso
            if ' - ' not in selected_text:
                return
                
            codigo = selected_text.split(' - ')[0]
            
            # Buscar curso
            curso = None
            for c in self.cursos:
                if c and hasattr(c, 'codigo') and c.codigo == codigo:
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
            self.course_info_label.config(
                text="Error al cargar información del curso",
                foreground='red'
            )
    
    def update_credits_validation(self):
        """Actualiza la validación de créditos"""
        try:
            student_text = self.estudiante_var.get()
            course_text = self.curso_var.get()
            
            if not student_text or not course_text or not self.controller:
                self.credits_info_label.config(
                    text="Seleccione estudiante y curso para validar créditos",
                    foreground='blue'
                )
                return
            
            # Validar formato de textos
            if '(' not in student_text or ')' not in student_text:
                return
            if ' - ' not in course_text:
                return
            
            # Obtener estudiante y curso
            documento = student_text.split('(')[-1].split(')')[0]
            codigo_curso = course_text.split(' - ')[0]
            
            estudiante = None
            for e in self.estudiantes:
                if e and hasattr(e, 'documento') and e.documento == documento:
                    estudiante = e
                    break
            
            curso = None
            for c in self.cursos:
                if c and hasattr(c, 'codigo') and c.codigo == codigo_curso:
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
        if not self.inscripcion and self.estudiante_var.get() and self.curso_var.get() and self.controller:
            try:
                # Validar formato
                student_text = self.estudiante_var.get()
                course_text = self.curso_var.get()
                
                if '(' in student_text and ')' in student_text and ' - ' in course_text:
                    # Obtener IDs
                    documento = student_text.split('(')[-1].split(')')[0]
                    codigo_curso = course_text.split(' - ')[0]
                    
                    estudiante = None
                    for e in self.estudiantes:
                        if e and hasattr(e, 'documento') and e.documento == documento:
                            estudiante = e
                            break
                    
                    if estudiante:
                        puede, mensaje = self.controller.can_enroll_in_course(estudiante.id, codigo_curso, 20)
                        if not puede:
                            errors.append(mensaje)
            except Exception as e:
                errors.append("Error al validar límite de créditos")
        
        return errors
    
    def save(self):
        """Guarda la inscripción"""
        if not self.controller:
            self.show_error("Error", "No se pudo acceder al controlador")
            return
            
        # Validar formulario
        errors = self.validate_form()
        if errors:
            error_msg = "Por favor corrija los siguientes errores:\n\n" + "\n".join(f"• {error}" for error in errors)
            self.show_error("Errores de Validación", error_msg)
            return
        
        try:
            # Validar formato de textos
            student_text = self.estudiante_var.get()
            course_text = self.curso_var.get()
            
            if '(' not in student_text or ')' not in student_text:
                self.show_error("Error", "Formato de estudiante inválido")
                return
            if ' - ' not in course_text:
                self.show_error("Error", "Formato de curso inválido")
                return
                
            # Obtener IDs
            documento = student_text.split('(')[-1].split(')')[0]
            codigo_curso = course_text.split(' - ')[0]
            
            # Buscar estudiante
            estudiante = None
            for e in self.estudiantes:
                if e and hasattr(e, 'documento') and e.documento == documento:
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
        if self.window:
            self.window.destroy()
    
    def show(self):
        """Muestra el formulario y retorna el resultado"""
        if self.window:
            self.window.wait_window()
        return self.result