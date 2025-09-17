# src/views/forms/curso_form.py
import tkinter as tk
from tkinter import ttk
from src.views.base_view import BaseView

class CursoForm(BaseView):
    """Formulario para crear/editar cursos"""
    
    def __init__(self, parent, title, curso=None):
        super().__init__(parent)
        self.title = title
        self.curso = curso
        self.result = False
        self.create_window()
    
    def create_window(self):
        """Crea la ventana del formulario"""
        self.window = tk.Toplevel(self.parent)
        self.window.title(self.title)
        self.window.geometry("500x350")
        self.center_window(self.window, 500, 350)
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
        form_frame = ttk.LabelFrame(main_frame, text="Información del Curso")
        form_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Grid del formulario
        form_grid = ttk.Frame(form_frame)
        form_grid.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Campos del formulario
        row = 0
        
        # Código
        ttk.Label(form_grid, text="Código *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.codigo_var = tk.StringVar()
        self.codigo_entry = ttk.Entry(form_grid, textvariable=self.codigo_var, width=30)
        self.codigo_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Nombre
        ttk.Label(form_grid, text="Nombre *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.nombre_var = tk.StringVar()
        self.nombre_entry = ttk.Entry(form_grid, textvariable=self.nombre_var, width=30)
        self.nombre_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Créditos
        ttk.Label(form_grid, text="Créditos *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.creditos_var = tk.StringVar()
        self.creditos_spinbox = ttk.Spinbox(
            form_grid, 
            from_=1, 
            to=10, 
            textvariable=self.creditos_var, 
            width=28
        )
        self.creditos_spinbox.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Docente
        ttk.Label(form_grid, text="Docente *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.docente_var = tk.StringVar()
        self.docente_entry = ttk.Entry(form_grid, textvariable=self.docente_var, width=30)
        self.docente_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Nota informativa
        info_label = ttk.Label(
            form_grid,
            text="* Campos obligatorios\nNota: El código puede contener letras, números y símbolos",
            font=('Arial', 8),
            foreground='gray'
        )
        info_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        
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
        
        # Cargar datos si es edición
        if self.curso:
            self.load_course_data()
        
        # Focus inicial
        self.codigo_entry.focus()
    
    def load_course_data(self):
        """Carga los datos del curso para edición"""
        self.codigo_var.set(self.curso.codigo)
        self.nombre_var.set(self.curso.nombre)
        self.creditos_var.set(str(self.curso.creditos))
        self.docente_var.set(self.curso.docente)
        
        # Si es edición, deshabilitar el campo código
        self.codigo_entry.config(state='disabled')
    
    def validate_form(self):
        """Valida todo el formulario"""
        errors = []
        
        # Código
        codigo = self.codigo_var.get().strip()
        if not codigo:
            errors.append("El código es obligatorio")
        elif len(codigo) < 2:
            errors.append("El código debe tener al menos 2 caracteres")
        
        # Nombre
        nombre = self.nombre_var.get().strip()
        if not nombre:
            errors.append("El nombre es obligatorio")
        elif len(nombre) < 3:
            errors.append("El nombre debe tener al menos 3 caracteres")
        
        # Créditos
        creditos_str = self.creditos_var.get().strip()
        if not creditos_str:
            errors.append("Los créditos son obligatorios")
        else:
            try:
                creditos = int(creditos_str)
                if creditos < 1 or creditos > 10:
                    errors.append("Los créditos deben estar entre 1 y 10")
            except ValueError:
                errors.append("Los créditos deben ser un número entero")
        
        # Docente
        docente = self.docente_var.get().strip()
        if not docente:
            errors.append("El docente es obligatorio")
        elif len(docente) < 3:
            errors.append("El nombre del docente debe tener al menos 3 caracteres")
        
        return errors
    
    def save(self):
        """Guarda el curso"""
        # Validar formulario
        errors = self.validate_form()
        if errors:
            error_msg = "Por favor corrija los siguientes errores:\n\n" + "\n".join(f"• {error}" for error in errors)
            self.show_error("Errores de Validación", error_msg)
            return
        
        try:
            # Preparar datos
            course_data = {
                'codigo': self.codigo_var.get().strip(),
                'nombre': self.nombre_var.get().strip(),
                'creditos': int(self.creditos_var.get().strip()),
                'docente': self.docente_var.get().strip()
            }
            
            # Guardar según si es nuevo o edición
            if self.curso:
                # Editar
                success = self.controller.update_course(self.curso.codigo, course_data)
                message = "Curso actualizado correctamente"
            else:
                # Crear nuevo
                success = self.controller.create_course(course_data)
                message = "Curso creado correctamente"
            
            if success:
                self.show_success("Éxito", message)
                self.result = True
                self.window.destroy()
            else:
                self.show_error("Error", "No se pudo guardar el curso")
                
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