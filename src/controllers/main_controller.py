# src/controllers/main_controller.py
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple
from src.modelos import Estudiante, Curso, Inscripcion, Matricula
from src.persistencia import PersistenciaCSV
from src.consultas import ConsultasAcademicas
from src.validaciones import validar_estudiante_completo, validar_correo, validar_documento, validar_fecha, validar_creditos, validar_nota

class MainController:
    """Controlador principal del sistema MiniSIGA"""
    
    def __init__(self):
        # Inicializar persistencia
        self.persistencia = PersistenciaCSV()
        
        # Cargar datos
        self.estudiantes = self.persistencia.cargar_estudiantes()
        self.cursos = self.persistencia.cargar_cursos()
        self.inscripciones = self.persistencia.cargar_inscripciones()
        self.matriculas = self.persistencia.cargar_matriculas()
        
        # Inicializar consultas
        self.consultas = ConsultasAcademicas(
            self.estudiantes, 
            self.cursos, 
            self.inscripciones, 
            self.matriculas
        )
        
        # Contadores para IDs
        self._next_student_id = self._get_next_id(self.estudiantes, 'E')
        self._next_course_id = self._get_next_id([c.codigo for c in self.cursos], 'C')
        self._next_inscription_id = self._get_next_id(self.inscripciones, 'I')
        self._next_matricula_id = self._get_next_id(self.matriculas, 'M')
    
    def _get_next_id(self, items, prefix):
        """Obtiene el siguiente ID disponible"""
        if not items:
            return 1
        
        max_id = 0
        for item in items:
            if hasattr(item, 'id'):
                id_str = item.id
            elif hasattr(item, 'codigo'):
                id_str = item.codigo if hasattr(item, 'codigo') else str(item)
            else:
                id_str = str(item)
            
            if id_str.startswith(prefix):
                try:
                    num = int(id_str[1:])
                    max_id = max(max_id, num)
                except ValueError:
                    continue
        
        return max_id + 1
    
    # === MÉTODOS DE ESTUDIANTES ===
    
    def get_all_students(self) -> List[Estudiante]:
        """Obtiene todos los estudiantes"""
        return self.estudiantes
    
    def create_student(self, student_data: Dict[str, Any]) -> bool:
        """Crea un nuevo estudiante"""
        try:
            # Validar datos
            errors = validar_estudiante_completo(student_data)
            if errors:
                raise ValueError(f"Errores de validación: {', '.join(errors)}")
            
            # Verificar duplicados
            if self.consultas.buscar_estudiante_por_documento(student_data['documento']):
                raise ValueError("Ya existe un estudiante con ese documento")
            
            if self.consultas.buscar_estudiante_por_correo(student_data['correo']):
                raise ValueError("Ya existe un estudiante con ese correo")
            
            # Crear estudiante
            estudiante = Estudiante(
                id=f"E{self._next_student_id}",
                documento=student_data['documento'],
                nombres=student_data['nombres'],
                apellidos=student_data['apellidos'],
                correo=student_data['correo'],
                fecha_nacimiento=student_data['fecha_nacimiento']
            )
            
            self.estudiantes.append(estudiante)
            self._next_student_id += 1
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error creando estudiante: {e}")
            return False
    
    def update_student(self, student_id: str, student_data: Dict[str, Any]) -> bool:
        """Actualiza un estudiante existente"""
        try:
            # Buscar estudiante
            estudiante = None
            for i, est in enumerate(self.estudiantes):
                if est.id == student_id:
                    estudiante = est
                    break
            
            if not estudiante:
                raise ValueError("Estudiante no encontrado")
            
            # Validar datos
            errors = validar_estudiante_completo(student_data)
            if errors:
                raise ValueError(f"Errores de validación: {', '.join(errors)}")
            
            # Verificar duplicados (excluyendo el estudiante actual)
            existing_doc = self.consultas.buscar_estudiante_por_documento(student_data['documento'])
            if existing_doc and existing_doc.id != student_id:
                raise ValueError("Ya existe otro estudiante con ese documento")
            
            existing_email = self.consultas.buscar_estudiante_por_correo(student_data['correo'])
            if existing_email and existing_email.id != student_id:
                raise ValueError("Ya existe otro estudiante con ese correo")
            
            # Actualizar datos
            estudiante.documento = student_data['documento']
            estudiante.nombres = student_data['nombres']
            estudiante.apellidos = student_data['apellidos']
            estudiante.correo = student_data['correo']
            estudiante.fecha_nacimiento = student_data['fecha_nacimiento']
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error actualizando estudiante: {e}")
            return False
    
    def delete_student(self, student_id: str) -> bool:
        """Elimina un estudiante"""
        try:
            # Verificar si tiene inscripciones o matrículas
            for inscripcion in self.inscripciones:
                if inscripcion.estudiante_id == student_id:
                    raise ValueError("No se puede eliminar: el estudiante tiene inscripciones")
            
            for matricula in self.matriculas:
                if matricula.estudiante_id == student_id:
                    raise ValueError("No se puede eliminar: el estudiante tiene matrículas")
            
            # Eliminar estudiante
            self.estudiantes = [est for est in self.estudiantes if est.id != student_id]
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error eliminando estudiante: {e}")
            return False
    
    def search_student_by_document(self, documento: str) -> Optional[Estudiante]:
        """Busca estudiante por documento"""
        return self.consultas.buscar_estudiante_por_documento(documento)
    
    def search_student_by_email(self, correo: str) -> Optional[Estudiante]:
        """Busca estudiante por correo"""
        return self.consultas.buscar_estudiante_por_correo(correo)
    
    def search_student_by_lastname_binary(self, apellido: str) -> Optional[Estudiante]:
        """Busca estudiante por apellido usando búsqueda binaria"""
        return self.consultas.buscar_binario_estudiante(apellido)
    
    def get_students_sorted_by_lastname(self) -> List[Estudiante]:
        """Obtiene estudiantes ordenados por apellido"""
        return self.consultas.listar_estudiantes_ordenados_por_apellido()
    
    def get_student_by_id(self, student_id: str) -> Optional[Estudiante]:
        """Busca estudiante por ID"""
        return self.consultas.buscar_estudiante_por_id(student_id)
    
    def calculate_age(self, fecha_nacimiento: str) -> int:
        """Calcula la edad a partir de la fecha de nacimiento"""
        try:
            fecha_nac = datetime.strptime(fecha_nacimiento, '%Y-%m-%d')
            today = datetime.now()
            age = today.year - fecha_nac.year
            if today.month < fecha_nac.month or (today.month == fecha_nac.month and today.day < fecha_nac.day):
                age -= 1
            return age
        except:
            return 0
    
    # === MÉTODOS DE CURSOS ===
    
    def get_all_courses(self) -> List[Curso]:
        """Obtiene todos los cursos"""
        return self.cursos
    
    def create_course(self, course_data: Dict[str, Any]) -> bool:
        """Crea un nuevo curso"""
        try:
            # Validar datos básicos
            if not course_data.get('codigo') or not course_data.get('nombre') or not course_data.get('docente'):
                raise ValueError("Código, nombre y docente son obligatorios")
            
            if not validar_creditos(course_data.get('creditos', 0)):
                raise ValueError("Los créditos deben estar entre 1 y 10")
            
            # Verificar duplicados
            if self.consultas.buscar_curso_por_codigo(course_data['codigo']):
                raise ValueError("Ya existe un curso con ese código")
            
            # Crear curso
            curso = Curso(
                codigo=course_data['codigo'],
                nombre=course_data['nombre'],
                creditos=course_data['creditos'],
                docente=course_data['docente']
            )
            
            self.cursos.append(curso)
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error creando curso: {e}")
            return False
    
    def update_course(self, course_code: str, course_data: Dict[str, Any]) -> bool:
        """Actualiza un curso existente"""
        try:
            # Buscar curso
            curso = None
            for c in self.cursos:
                if c.codigo == course_code:
                    curso = c
                    break
            
            if not curso:
                raise ValueError("Curso no encontrado")
            
            # Validar datos
            if not course_data.get('nombre') or not course_data.get('docente'):
                raise ValueError("Nombre y docente son obligatorios")
            
            if not validar_creditos(course_data.get('creditos', 0)):
                raise ValueError("Los créditos deben estar entre 1 y 10")
            
            # Actualizar datos (no se puede cambiar el código)
            curso.nombre = course_data['nombre']
            curso.creditos = course_data['creditos']
            curso.docente = course_data['docente']
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error actualizando curso: {e}")
            return False
    
    def delete_course(self, course_code: str) -> bool:
        """Elimina un curso"""
        try:
            # Verificar si tiene estudiantes inscritos
            if self.consultas.tiene_estudiantes_inscritos(course_code):
                raise ValueError("No se puede eliminar: el curso tiene estudiantes inscritos")
            
            # Eliminar curso
            self.cursos = [c for c in self.cursos if c.codigo != course_code]
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error eliminando curso: {e}")
            return False
    
    def get_course_by_code(self, course_code: str) -> Optional[Curso]:
        """Busca curso por código"""
        return self.consultas.buscar_curso_por_codigo(course_code)
    
    def get_students_count_by_course(self, course_code: str) -> int:
        """Obtiene el número de estudiantes inscritos en un curso"""
        count = 0
        for inscripcion in self.inscripciones:
            if inscripcion.curso_codigo == course_code:
                count += 1
        return count
    
    # === MÉTODOS DE INSCRIPCIONES ===
    
    def get_all_inscriptions(self) -> List[Tuple[Inscripcion, Estudiante, Curso, str]]:
        """Obtiene todas las inscripciones con información completa"""
        inscripciones_completas = []
        
        for inscripcion in self.inscripciones:
            estudiante = self.consultas.buscar_estudiante_por_id(inscripcion.estudiante_id)
            curso = self.consultas.buscar_curso_por_codigo(inscripcion.curso_codigo)
            
            if estudiante and curso:
                # Determinar estado (si está matriculado o no)
                estado = "Pendiente"
                for matricula in self.matriculas:
                    if matricula.inscripcion_id == inscripcion.id:
                        estado = "Matriculado"
                        break
                
                inscripciones_completas.append((inscripcion, estudiante, curso, estado))
        
        return inscripciones_completas
    
    def create_inscription(self, inscription_data: Dict[str, Any]) -> bool:
        """Crea una nueva inscripción"""
        try:
            # Validar datos
            if not inscription_data.get('estudiante_id') or not inscription_data.get('curso_codigo'):
                raise ValueError("Estudiante y curso son obligatorios")
            
            if not validar_fecha(inscription_data.get('fecha_inscripcion', '')):
                raise ValueError("Fecha de inscripción inválida")
            
            # Verificar si puede inscribirse
            puede, mensaje = self.consultas.puede_inscribirse_curso(
                inscription_data['estudiante_id'],
                inscription_data['curso_codigo'],
                20  # Límite actualizado a 20 créditos
            )
            
            if not puede:
                raise ValueError(mensaje)
            
            # Crear inscripción
            inscripcion = Inscripcion(
                id=f"I{self._next_inscription_id}",
                estudiante_id=inscription_data['estudiante_id'],
                curso_codigo=inscription_data['curso_codigo'],
                fecha_inscripcion=inscription_data['fecha_inscripcion']
            )
            
            self.inscripciones.append(inscripcion)
            self._next_inscription_id += 1
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error creando inscripción: {e}")
            return False
    
    def update_inscription(self, inscription_id: str, inscription_data: Dict[str, Any]) -> bool:
        """Actualiza una inscripción existente"""
        try:
            # Buscar inscripción
            inscripcion = None
            for i in self.inscripciones:
                if i.id == inscription_id:
                    inscripcion = i
                    break
            
            if not inscripcion:
                raise ValueError("Inscripción no encontrada")
            
            # Validar fecha
            if not validar_fecha(inscription_data.get('fecha_inscripcion', '')):
                raise ValueError("Fecha de inscripción inválida")
            
            # Actualizar solo la fecha (no se pueden cambiar estudiante ni curso)
            inscripcion.fecha_inscripcion = inscription_data['fecha_inscripcion']
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error actualizando inscripción: {e}")
            return False
    
    def delete_inscription(self, inscription_id: str) -> bool:
        """Elimina una inscripción"""
        try:
            # Verificar si ya está matriculada
            for matricula in self.matriculas:
                if matricula.inscripcion_id == inscription_id:
                    raise ValueError("No se puede eliminar: la inscripción ya está matriculada")
            
            # Eliminar inscripción
            self.inscripciones = [i for i in self.inscripciones if i.id != inscription_id]
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error eliminando inscripción: {e}")
            return False
    
    def can_enroll_in_course(self, student_id: str, course_code: str, credit_limit: int = 20) -> Tuple[bool, str]:
        """Verifica si un estudiante puede inscribirse en un curso"""
        return self.consultas.puede_inscribirse_curso(student_id, course_code, credit_limit)
    
    def get_student_enrolled_credits(self, student_id: str) -> int:
        """Obtiene los créditos inscritos de un estudiante"""
        return self.consultas.obtener_creditos_inscritos_por_estudiante(student_id)
    
    def get_student_inscriptions(self, student_id: str) -> List[Tuple[Inscripcion, Curso]]:
        """Obtiene las inscripciones de un estudiante con información del curso"""
        inscripciones_estudiante = []
        
        for inscripcion in self.inscripciones:
            if inscripcion.estudiante_id == student_id:
                curso = self.consultas.buscar_curso_por_codigo(inscripcion.curso_codigo)
                if curso:
                    inscripciones_estudiante.append((inscripcion, curso))
        
        return inscripciones_estudiante
    
    def create_matricula_from_inscription(self, inscription_id: str) -> bool:
        """Crea una matrícula a partir de una inscripción"""
        try:
            # Buscar inscripción
            inscripcion = self.consultas.buscar_inscripcion_por_id(inscription_id)
            if not inscripcion:
                raise ValueError("Inscripción no encontrada")
            
            # Verificar si ya está matriculada
            for matricula in self.matriculas:
                if matricula.inscripcion_id == inscription_id:
                    raise ValueError("La inscripción ya está matriculada")
            
            # Crear matrícula
            matricula = Matricula(
                id=f"M{self._next_matricula_id}",
                inscripcion_id=inscripcion.id,
                estudiante_id=inscripcion.estudiante_id,
                curso_codigo=inscripcion.curso_codigo,
                fecha_matricula=inscripcion.fecha_inscripcion,
                nota=None
            )
            
            self.matriculas.append(matricula)
            self._next_matricula_id += 1
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error creando matrícula: {e}")
            return False
    
    # === MÉTODOS DE MATRÍCULAS ===
    
    def get_all_matriculas_with_details(self) -> List[Tuple[Matricula, Inscripcion, Estudiante, Curso]]:
        """Obtiene todas las matrículas con información completa"""
        return self.consultas.obtener_matriculas_con_inscripcion()
    
    def assign_grade(self, matricula_id: str, nota: float) -> bool:
        """Asigna una nota a una matrícula"""
        try:
            if not validar_nota(nota):
                raise ValueError("La nota debe estar entre 0.0 y 5.0")
            
            # Buscar matrícula
            matricula = None
            for m in self.matriculas:
                if m.id == matricula_id:
                    matricula = m
                    break
            
            if not matricula:
                raise ValueError("Matrícula no encontrada")
            
            # Asignar nota
            matricula.nota = nota
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error asignando nota: {e}")
            return False
    
    def delete_matricula(self, matricula_id: str) -> bool:
        """Elimina una matrícula"""
        try:
            # Eliminar matrícula
            self.matriculas = [m for m in self.matriculas if m.id != matricula_id]
            
            # Actualizar consultas
            self._update_consultas()
            
            return True
            
        except Exception as e:
            print(f"Error eliminando matrícula: {e}")
            return False
    
    # === MÉTODOS DE CONSULTAS Y REPORTES ===
    
    def get_top_grades_by_course(self, course_code: str, top: int = 3) -> List[Tuple[Estudiante, float]]:
        """Obtiene los mejores promedios de un curso"""
        return self.consultas.obtener_top_promedios_por_curso(course_code, top)
    
    def get_failed_students(self, min_grade: float = 3.0) -> List[Tuple[Estudiante, Curso, float]]:
        """Obtiene estudiantes reprobados"""
        return self.consultas.obtener_reprobados(min_grade)
    
    def get_unique_email_domains(self) -> List[str]:
        """Obtiene dominios de correo únicos"""
        return self.consultas.obtener_dominios_correo_unicos()
    
    def get_pass_fail_statistics(self) -> Dict[str, int]:
        """Obtiene estadísticas de aprobados y reprobados"""
        aprobados = 0
        reprobados = 0
        
        for matricula in self.matriculas:
            if matricula.nota is not None:
                if matricula.nota >= 3.0:
                    aprobados += 1
                else:
                    reprobados += 1
        
        return {
            'aprobados': aprobados,
            'reprobados': reprobados
        }
    
    def get_dashboard_stats(self) -> Dict[str, Any]:
        """Obtiene estadísticas para el dashboard"""
        # Estadísticas básicas
        total_estudiantes = len(self.estudiantes)
        total_cursos = len(self.cursos)
        total_inscripciones = len(self.inscripciones)
        total_matriculas = len(self.matriculas)
        
        # Promedio global
        notas = [m.nota for m in self.matriculas if m.nota is not None]
        promedio_global = sum(notas) / len(notas) if notas else 0.0
        
        # Tasa de aprobación
        aprobados = sum(1 for nota in notas if nota >= 3.0)
        tasa_aprobacion = (aprobados / len(notas) * 100) if notas else 0.0
        
        # Distribución de notas
        distribucion_notas = {
            'reprobados': sum(1 for nota in notas if nota < 3.0),
            'aceptable': sum(1 for nota in notas if 3.0 <= nota < 3.5),
            'bueno': sum(1 for nota in notas if 3.5 <= nota < 4.0),
            'sobresaliente': sum(1 for nota in notas if 4.0 <= nota < 4.5),
            'excelente': sum(1 for nota in notas if nota >= 4.5)
        }
        
        # Estudiantes por curso
        estudiantes_por_curso = {}
        for curso in self.cursos:
            count = self.get_students_count_by_course(curso.codigo)
            if count > 0:
                estudiantes_por_curso[f"{curso.codigo} - {curso.nombre}"] = count
        
        return {
            'total_estudiantes': total_estudiantes,
            'total_cursos': total_cursos,
            'total_inscripciones': total_inscripciones,
            'total_matriculas': total_matriculas,
            'promedio_global': promedio_global,
            'tasa_aprobacion': tasa_aprobacion,
            'distribucion_notas': distribucion_notas,
            'estudiantes_por_curso': estudiantes_por_curso
        }
    
    # === MÉTODOS DE PERSISTENCIA ===
    
    def save_all_data(self):
        """Guarda todos los datos"""
        try:
            self.persistencia.guardar_estudiantes(self.estudiantes)
            self.persistencia.guardar_cursos(self.cursos)
            self.persistencia.guardar_inscripciones(self.inscripciones)
            self.persistencia.guardar_matriculas(self.matriculas)
            return True
        except Exception as e:
            print(f"Error guardando datos: {e}")
            return False
    
    def export_to_json(self) -> bool:
        """Exporta los datos a JSON"""
        try:
            archivo = self.persistencia.exportar_json(
                self.estudiantes, 
                self.cursos, 
                self.inscripciones, 
                self.matriculas
            )
            print(f"Datos exportados a: {archivo}")
            return True
        except Exception as e:
            print(f"Error exportando a JSON: {e}")
            return False
    
    def _update_consultas(self):
        """Actualiza el objeto de consultas con los datos actuales"""
        self.consultas = ConsultasAcademicas(
            self.estudiantes, 
            self.cursos, 
            self.inscripciones, 
            self.matriculas
        )