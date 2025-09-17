# src/views/base_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod

class BaseView(ABC):
    """Clase base para todas las vistas"""
    
    def __init__(self, parent=None):
        self.parent = parent
        self.window = None
        self.controller = None
    
    def set_controller(self, controller):
        """Establece el controlador para esta vista"""
        self.controller = controller
    
    @abstractmethod
    def create_widgets(self):
        """Crea los widgets de la vista"""
        pass
    
    def show_error(self, title, message):
        """Muestra un mensaje de error"""
        messagebox.showerror(title, message)
    
    def show_success(self, title, message):
        """Muestra un mensaje de éxito"""
        messagebox.showinfo(title, message)
    
    def show_warning(self, title, message):
        """Muestra un mensaje de advertencia"""
        messagebox.showwarning(title, message)
    
    def ask_confirmation(self, title, message):
        """Pide confirmación al usuario"""
        return messagebox.askyesno(title, message)
    
    def center_window(self, window, width, height):
        """Centra una ventana en la pantalla"""
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        
        window.geometry(f"{width}x{height}+{x}+{y}")