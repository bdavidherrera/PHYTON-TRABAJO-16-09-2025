# MiniSIGA - Sistema de Información de Gestión Académica
## Versión con Interfaz Gráfica (Tkinter)

### Descripción
MiniSIGA es un sistema completo de gestión académica desarrollado en Python con interfaz gráfica usando Tkinter. Implementa una arquitectura MVC (Modelo-Vista-Controlador) y proporciona todas las funcionalidades necesarias para la gestión de estudiantes, cursos, inscripciones y matrículas.

### Características Principales

#### 🎯 Funcionalidades Implementadas
- **Gestión de Estudiantes**: CRUD completo con validaciones
- **Gestión de Cursos**: Creación, edición y eliminación de cursos
- **Sistema de Inscripciones**: Control de límite de créditos (20 créditos máximo)
- **Gestión de Matrículas**: Asignación de notas y seguimiento académico
- **Dashboard Interactivo**: KPIs y gráficos en tiempo real
- **Consultas y Reportes**: Búsquedas avanzadas y reportes estadísticos
- **Exportación de Datos**: Exportación a formato JSON

#### 🏗️ Arquitectura MVC
- **Modelo**: Clases de datos (Estudiante, Curso, Inscripción, Matrícula)
- **Vista**: Interfaz gráfica con Tkinter organizada en módulos
- **Controlador**: Lógica de negocio y coordinación entre modelo y vista

#### 📊 Dashboard y Visualizaciones
- KPIs en tiempo real (total estudiantes, cursos, inscripciones, etc.)
- Gráficos de distribución de notas
- Gráficos de estudiantes por curso
- Estadísticas de aprobación/reprobación

#### 🔍 Sistema de Consultas
- Búsqueda por documento, correo y apellido
- Búsqueda binaria optimizada
- Reportes de top promedios por curso
- Listado de estudiantes reprobados
- Análisis de dominios de correo

### Requisitos del Sistema

#### Dependencias
```bash
pip install matplotlib>=3.5.0
```

#### Versión de Python
- Python 3.8 o superior
- Tkinter (incluido en la instalación estándar de Python)

### Instalación y Ejecución

1. **Clonar o descargar el proyecto**
2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Ejecutar la aplicación**:
   ```bash
   python src/main_gui.py
   ```

### Estructura del Proyecto

```
MiniSIGA/
├── src/
│   ├── controllers/
│   │   └── main_controller.py      # Controlador principal
│   ├── views/
│   │   ├── base_view.py           # Clase base para vistas
│   │   ├── main_view.py           # Vista principal
│   │   ├── dashboard_view.py      # Dashboard con KPIs
│   │   ├── estudiantes_view.py    # Gestión de estudiantes
│   │   ├── cursos_view.py         # Gestión de cursos
│   │   ├── inscripciones_view.py  # Gestión de inscripciones
│   │   ├── matriculas_view.py     # Gestión de matrículas
│   │   ├── consultas_view.py      # Consultas y reportes
│   │   └── forms/
│   │       ├── estudiante_form.py # Formulario de estudiantes
│   │       ├── curso_form.py      # Formulario de cursos
│   │       └── inscripcion_form.py # Formulario de inscripciones
│   ├── modelos.py                 # Modelos de datos
│   ├── persistencia.py            # Manejo de archivos CSV/JSON
│   ├── consultas.py               # Lógica de consultas
│   ├── validaciones.py            # Validaciones de datos
│   └── main_gui.py                # Punto de entrada GUI
├── datos/
│   ├── estudiantes.csv
│   ├── cursos.csv
│   ├── inscripciones.csv
│   └── matriculas.csv
├── requirements.txt
└── README_GUI.md
```

### Guía de Uso

#### 1. Dashboard
- **KPIs**: Visualización de métricas clave del sistema
- **Gráficos**: Distribución de notas y estudiantes por curso
- **Acciones Rápidas**: Botones para tareas comunes

#### 2. Gestión de Estudiantes
- **Crear**: Formulario con validaciones en tiempo real
- **Editar**: Modificación de datos existentes
- **Eliminar**: Con verificación de dependencias
- **Buscar**: Por documento, correo o apellido
- **Ordenar**: Lista ordenada por apellido

#### 3. Gestión de Cursos
- **CRUD Completo**: Crear, leer, actualizar, eliminar
- **Validaciones**: Códigos únicos, créditos válidos
- **Información**: Número de estudiantes inscritos

#### 4. Sistema de Inscripciones
- **Control de Créditos**: Límite máximo de 20 créditos
- **Validaciones**: Evita inscripciones duplicadas
- **Estados**: Pendiente o Matriculado
- **Filtros**: Por estudiante, curso y estado

#### 5. Gestión de Matrículas
- **Asignación de Notas**: Escala 0.0 - 5.0
- **Estados**: Aprobado (≥3.0) o Reprobado (<3.0)
- **Estadísticas**: Promedios y tasas de aprobación
- **Filtros Avanzados**: Múltiples criterios

#### 6. Consultas y Reportes
- **Búsquedas**: Documento, correo, apellido (binaria)
- **Reportes**: Top promedios, reprobados, dominios
- **Gráficos**: Visualizaciones interactivas
- **Exportación**: Datos en formato JSON

### Validaciones Implementadas

#### Estudiantes
- Documento: Solo números, 6-15 dígitos, único
- Correo: Formato válido, único
- Fecha: Formato YYYY-MM-DD, edad mínima 1 año
- Nombres/Apellidos: Obligatorios

#### Cursos
- Código: Único, acepta letras, números y símbolos
- Créditos: Entre 1 y 10
- Nombre y Docente: Obligatorios

#### Inscripciones
- Límite de créditos: Máximo 20 por estudiante
- Sin duplicados: Un estudiante por curso
- Fechas válidas: Formato correcto

#### Notas
- Rango: 0.0 - 5.0
- Aprobación: ≥ 3.0

### Características Técnicas

#### Arquitectura MVC
- **Separación de responsabilidades**
- **Código mantenible y escalable**
- **Fácil testing y debugging**

#### Interfaz de Usuario
- **Diseño intuitivo** con pestañas organizadas
- **Validaciones en tiempo real**
- **Mensajes informativos** y de error
- **Tablas interactivas** con ordenamiento
- **Formularios modales** para edición

#### Persistencia de Datos
- **Archivos CSV** para almacenamiento
- **Exportación JSON** para respaldos
- **Guardado automático** al cerrar
- **Carga automática** al iniciar

#### Rendimiento
- **Búsqueda binaria** para consultas rápidas
- **Actualización incremental** de vistas
- **Validaciones eficientes**

### Mejoras Implementadas (Según Notas)

1. **Edad Mínima**: Cambiada a 1 año (era 10 años)
2. **Códigos de Curso**: Aceptan asteriscos y símbolos
3. **Límite de Créditos**: Aumentado a 20 (era 18)

### Casos de Uso Principales

1. **Inscripción de Estudiante**:
   - Crear estudiante → Inscribir en cursos → Matricular → Asignar notas

2. **Gestión Académica**:
   - Consultar promedios → Identificar reprobados → Generar reportes

3. **Análisis Estadístico**:
   - Dashboard → Gráficos → Exportar datos

### Manejo de Errores

- **Validaciones preventivas** en formularios
- **Mensajes descriptivos** de error
- **Confirmaciones** para acciones destructivas
- **Rollback automático** en caso de errores

### Soporte y Mantenimiento

El sistema está diseñado para ser:
- **Fácil de mantener** con código bien documentado
- **Extensible** para nuevas funcionalidades
- **Robusto** con manejo completo de errores
- **Eficiente** con algoritmos optimizados

### Conclusión

MiniSIGA GUI proporciona una solución completa y profesional para la gestión académica, combinando una interfaz intuitiva con funcionalidades robustas y una arquitectura sólida. El sistema cumple con todos los requerimientos especificados y está preparado para uso en entornos educativos reales.