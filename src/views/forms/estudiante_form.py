# src/views/forms/estudiante_form.py
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from src.views.base_view import BaseView

class EstudianteForm(BaseView):
    """Formulario para crear/editar estudiantes"""
    
    def __init__(self, parent, title, estudiante=None):
        super().__init__(parent)
        self.title = title
        self.estudiante = estudiante
        self.result = False
        self.create_window()
    
    def create_window(self):
        """Crea la ventana del formulario"""
        self.window = tk.Toplevel(self.parent)
        self.window.title(self.title)
        self.window.geometry("500x400")
        self.center_window(self.window, 500, 400)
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
        form_frame = ttk.LabelFrame(main_frame, text="Información del Estudiante")
        form_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Grid del formulario
        form_grid = ttk.Frame(form_frame)
        form_grid.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Campos del formulario
        row = 0
        
        # Documento
        ttk.Label(form_grid, text="Documento *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.documento_var = tk.StringVar()
        self.documento_entry = ttk.Entry(form_grid, textvariable=self.documento_var, width=30)
        self.documento_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Nombres
        ttk.Label(form_grid, text="Nombres *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.nombres_var = tk.StringVar()
        self.nombres_entry = ttk.Entry(form_grid, textvariable=self.nombres_var, width=30)
        self.nombres_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Apellidos
        ttk.Label(form_grid, text="Apellidos *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.apellidos_var = tk.StringVar()
        self.apellidos_entry = ttk.Entry(form_grid, textvariable=self.apellidos_var, width=30)
        self.apellidos_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Correo
        ttk.Label(form_grid, text="Correo *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.correo_var = tk.StringVar()
        self.correo_entry = ttk.Entry(form_grid, textvariable=self.correo_var, width=30)
        self.correo_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        row += 1
        
        # Fecha de nacimiento
        ttk.Label(form_grid, text="Fecha Nacimiento *:").grid(row=row, column=0, sticky=tk.W, pady=5)
        fecha_frame = ttk.Frame(form_grid)
        fecha_frame.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        self.fecha_var = tk.StringVar()
        self.fecha_entry = ttk.Entry(fecha_frame, textvariable=self.fecha_var, width=15)
        self.fecha_entry.pack(side=tk.LEFT)
        
        ttk.Label(fecha_frame, text="(YYYY-MM-DD)").pack(side=tk.LEFT, padx=(5, 0))
        row += 1
        
        # Nota informativa
        info_label = ttk.Label(
            form_grid,
            text="* Campos obligatorios",
            font=('Arial', 8),
            foreground='gray'
        )
        info_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        
        # Validaciones en tiempo real
        self.documento_entry.bind('<KeyRelease>', self.validate_documento)
        self.correo_entry.bind('<KeyRelease>', self.validate_correo)
        self.fecha_entry.bind('<KeyRelease>', self.validate_fecha)
        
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
        if self.estudiante:
            self.load_student_data()
        
        # Focus inicial
        self.documento_entry.focus()
    
    def load_student_data(self):
        """Carga los datos del estudiante para edición"""
        self.documento_var.set(self.estudiante.documento)
        self.nombres_var.set(self.estudiante.nombres)
        self.apellidos_var.set(self.estudiante.apellidos)
        self.correo_var.set(self.estudiante.correo)
        self.fecha_var.set(self.estudiante.fecha_nacimiento)
    
    def validate_documento(self, event=None):
        """Valida el documento en tiempo real"""
        documento = self.documento_var.get()
        if documento and not documento.isdigit():
            # Remover caracteres no numéricos
            clean_doc = ''.join(filter(str.isdigit, documento))
            self.documento_var.set(clean_doc)
    
    def validate_correo(self, event=None):
        """Valida el correo en tiempo real"""
        correo = self.correo_var.get()
        # Aquí podrías agregar validación visual del formato de correo
        pass
    
    def validate_fecha(self, event=None):
        """Valida la fecha en tiempo real"""
        fecha = self.fecha_var.get()
        # Aquí podrías agregar validación visual del formato de fecha
        pass
    
    def validate_form(self):
        """Valida todo el formulario"""
        errors = []
        
        # Documento
        documento = self.documento_var.get().strip()
        if not documento:
            errors.append("El documento es obligatorio")
        elif not documento.isdigit():
            errors.append("El documento debe contener solo números")
        elif len(documento) < 6 or len(documento) > 15:
            errors.append("El documento debe tener entre 6 y 15 dígitos")
        
        # Nombres
        nombres = self.nombres_var.get().strip()
        if not nombres:
            errors.append("Los nombres son obligatorios")
        
        # Apellidos
        apellidos = self.apellidos_var.get().strip()
        if not apellidos:
            errors.append("Los apellidos son obligatorios")
        
        # Correo
        correo = self.correo_var.get().strip()
        if not correo:
            errors.append("El correo es obligatorio")
        elif '@' not in correo or '.' not in correo:
            errors.append("El formato del correo no es válido")
        
        # Fecha
        fecha = self.fecha_var.get().strip()
        if not fecha:
            errors.append("La fecha de nacimiento es obligatoria")
        else:
            try:
                fecha_obj = datetime.strptime(fecha, '%Y-%m-%d')
                # Validar edad mínima (10 años) y máxima (100 años)
                today = datetime.now()
                age = today.year - fecha_obj.year
                if today.month < fecha_obj.month or (today.month == fecha_obj.month and today.day < fecha_obj.day):
                    age -= 1
                
                if age < 1:  # Cambiado de 10 a 1 según las notas de mejora
                    errors.append("El estudiante debe tener al menos 1 año de edad")
                elif age > 100:
                    errors.append("La edad no puede ser mayor a 100 años")
                    
            except ValueError:
                errors.append("La fecha debe estar en formato YYYY-MM-DD")
        
        return errors
    
    def save(self):
        """Guarda el estudiante"""
        # Validar formulario
        errors = self.validate_form()
        if errors:
            error_msg = "Por favor corrija los siguientes errores:\n\n" + "\n".join(f"• {error}" for error in errors)
            self.show_error("Errores de Validación", error_msg)
            return
        
        try:
            # Preparar datos
            student_data = {
                'documento': self.documento_var.get().strip(),
                'nombres': self.nombres_var.get().strip(),
                'apellidos': self.apellidos_var.get().strip(),
                'correo': self.correo_var.get().strip(),
                'fecha_nacimiento': self.fecha_var.get().strip()
            }
            
            # Guardar según si es nuevo o edición
            if self.estudiante:
                # Editar
                success = self.controller.update_student(self.estudiante.id, student_data)
                message = "Estudiante actualizado correctamente"
            else:
                # Crear nuevo
                success = self.controller.create_student(student_data)
                message = "Estudiante creado correctamente"
            
            if success:
                self.show_success("Éxito", message)
                self.result = True
                self.window.destroy()
            else:
                self.show_error("Error", "No se pudo guardar el estudiante")
                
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