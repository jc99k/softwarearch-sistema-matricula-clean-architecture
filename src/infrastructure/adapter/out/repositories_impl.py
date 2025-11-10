# src/infrastructure/adapter/out/repositories_impl.py
from typing import List, Optional

from src.application.port.out.repositories import MatriculaRepository
from src.domain.entities.calificacion import Calificacion
from src.domain.entities.carrera import Carrera
from src.domain.entities.curso import Curso
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.profesor import Profesor
from src.domain.entities.seccion import Seccion
from src.domain.repositories.calificacion import CalificacionRepository
from src.domain.repositories.carrera import CarreraRepository
from src.domain.repositories.curso import CursoRepository
from src.domain.repositories.estudiante import EstudianteRepository
from src.domain.repositories.facultad import FacultadRepository
from src.domain.repositories.profesor import ProfesorRepository
from src.domain.repositories.seccion import SeccionRepository


class InMemoryFacultadRepository(FacultadRepository):
    def __init__(self):
        self._facultades = {}
        self._next_id = 1

    def guardar(self, facultad: Facultad) -> Facultad:
        if not facultad.facultad_id:
            facultad.facultad_id = self._next_id
            self._next_id += 1
        self._facultades[facultad.facultad_id] = facultad
        return facultad

    def obtener_por_id(self, facultad_id: int) -> Optional[Facultad]:
        return self._facultades.get(facultad_id)

    def obtener_todos(self) -> List[Facultad]:
        return list(self._facultades.values())

    def actualizar(self, facultad: Facultad) -> Facultad:
        if facultad.facultad_id in self._facultades:
            self._facultades[facultad.facultad_id] = facultad
            return facultad
        raise ValueError(f"Facultad with id {facultad.facultad_id} not found.")

    def eliminar(self, facultad_id: int) -> None:
        if facultad_id in self._facultades:
            del self._facultades[facultad_id]
        else:
            raise ValueError(f"Facultad with id {facultad_id} not found.")


class InMemoryMatriculaRepository(MatriculaRepository):
    def __init__(self):
        self._matriculas = {}
        self._next_id = 1

    def guardar(self, matricula: Matricula) -> Matricula:
        if not matricula.matricula_id:
            matricula.matricula_id = self._next_id
            self._next_id += 1
        self._matriculas[matricula.matricula_id] = matricula
        return matricula

    def obtener_por_id(self, matricula_id: int) -> Optional[Matricula]:
        return self._matriculas.get(matricula_id)

    def obtener_por_estudiante_y_seccion(
        self, estudiante_id: int, seccion_id: int
    ) -> Optional[Matricula]:
        for matricula in self._matriculas.values():
            if (
                matricula.estudiante_id == estudiante_id
                and matricula.seccion_id == seccion_id
            ):
                return matricula
        return None

    def listar_por_estudiante(self, estudiante_id: int) -> List[Matricula]:
        return [
            m for m in self._matriculas.values() if m.estudiante_id == estudiante_id
        ]


class InMemoryEstudianteRepository(EstudianteRepository):
    def __init__(self):
        self._estudiantes = {}
        self._next_id = 1

    def guardar(self, estudiante: Estudiante) -> Estudiante:
        if not estudiante.estudiante_id:
            estudiante.estudiante_id = self._next_id
            self._next_id += 1
        self._estudiantes[estudiante.estudiante_id] = estudiante
        return estudiante

    def obtener_por_id(self, estudiante_id: int) -> Optional[Estudiante]:
        return self._estudiantes.get(estudiante_id)

    def obtener_todos(self) -> List[Estudiante]:
        return list(self._estudiantes.values())

    def actualizar(self, estudiante: Estudiante) -> Estudiante:
        if estudiante.estudiante_id in self._estudiantes:
            self._estudiantes[estudiante.estudiante_id] = estudiante
            return estudiante
        raise ValueError(f"Estudiante with id {estudiante.estudiante_id} not found.")

    def eliminar(self, estudiante_id: int) -> None:
        if estudiante_id in self._estudiantes:
            del self._estudiantes[estudiante_id]
        else:
            raise ValueError(f"Estudiante with id {estudiante_id} not found.")


class InMemoryCarreraRepository(CarreraRepository):
    def __init__(self):
        self._carreras = {}
        self._next_id = 1

    def guardar(self, carrera: Carrera) -> Carrera:
        if not carrera.carrera_id:
            carrera.carrera_id = self._next_id
            self._next_id += 1
        self._carreras[carrera.carrera_id] = carrera
        return carrera

    def obtener_por_id(self, carrera_id: int) -> Optional[Carrera]:
        return self._carreras.get(carrera_id)

    def obtener_todos(self) -> List[Carrera]:
        return list(self._carreras.values())

    def actualizar(self, carrera: Carrera) -> Carrera:
        if carrera.carrera_id in self._carreras:
            self._carreras[carrera.carrera_id] = carrera
            return carrera
        raise ValueError(f"Carrera with id {carrera.carrera_id} not found.")

    def eliminar(self, carrera_id: int) -> None:
        if carrera_id in self._carreras:
            del self._carreras[carrera_id]
        else:
            raise ValueError(f"Carrera with id {carrera_id} not found.")


class InMemoryProfesorRepository(ProfesorRepository):
    def __init__(self):
        self._profesores = {}
        self._next_id = 1

    def guardar(self, profesor: Profesor) -> Profesor:
        if not profesor.profesor_id:
            profesor.profesor_id = self._next_id
            self._next_id += 1
        self._profesores[profesor.profesor_id] = profesor
        return profesor

    def obtener_por_id(self, profesor_id: int) -> Optional[Profesor]:
        return self._profesores.get(profesor_id)

    def obtener_todos(self) -> List[Profesor]:
        return list(self._profesores.values())

    def actualizar(self, profesor: Profesor) -> Profesor:
        if profesor.profesor_id in self._profesores:
            self._profesores[profesor.profesor_id] = profesor
            return profesor
        raise ValueError(f"Profesor with id {profesor.profesor_id} not found.")

    def eliminar(self, profesor_id: int) -> None:
        if profesor_id in self._profesores:
            del self._profesores[profesor_id]
        else:
            raise ValueError(f"Profesor with id {profesor_id} not found.")


class InMemoryCursoRepository(CursoRepository):
    def __init__(self):
        self._cursos = {}
        self._next_id = 1
        self._prerrequisitos = {}  # curso_id -> List[curso_id]

    def guardar(self, curso: Curso) -> Curso:
        if not curso.curso_id:
            curso.curso_id = self._next_id
            self._next_id += 1
        self._cursos[curso.curso_id] = curso
        return curso

    def obtener_por_id(self, curso_id: int) -> Optional[Curso]:
        return self._cursos.get(curso_id)

    def obtener_por_codigo(self, codigo: str) -> Optional[Curso]:
        for curso in self._cursos.values():
            if curso.codigo.valor == codigo:
                return curso
        return None

    def listar_por_carrera(self, carrera_id: int) -> List[Curso]:
        return [c for c in self._cursos.values() if c.carrera_id == carrera_id]

    def obtener_prerrequisitos(self, curso_id: int) -> List[Curso]:
        prereq_ids = self._prerrequisitos.get(curso_id, [])
        return [self._cursos[pid] for pid in prereq_ids if pid in self._cursos]

    def obtener_todos(self) -> List[Curso]:
        return list(self._cursos.values())

    def actualizar(self, curso: Curso) -> Curso:
        if curso.curso_id in self._cursos:
            self._cursos[curso.curso_id] = curso
            return curso
        raise ValueError(f"Curso with id {curso.curso_id} not found.")

    def eliminar(self, curso_id: int) -> None:
        if curso_id in self._cursos:
            del self._cursos[curso_id]
        else:
            raise ValueError(f"Curso with id {curso_id} not found.")


class InMemorySeccionRepository(SeccionRepository):
    def __init__(self):
        self._secciones = {}
        self._next_id = 1

    def guardar(self, seccion: Seccion) -> Seccion:
        if not seccion.seccion_id:
            seccion.seccion_id = self._next_id
            self._next_id += 1
        self._secciones[seccion.seccion_id] = seccion
        return seccion

    def obtener_por_id(self, seccion_id: int) -> Optional[Seccion]:
        return self._secciones.get(seccion_id)

    def listar_por_periodo(self, periodo_academico: str) -> List[Seccion]:
        return [
            s
            for s in self._secciones.values()
            if s.periodo_academico.valor == periodo_academico
        ]

    def listar_por_profesor(
        self, profesor_id: int, periodo_academico: str
    ) -> List[Seccion]:
        return [
            s
            for s in self._secciones.values()
            if s.profesor_id == profesor_id
            and s.periodo_academico.valor == periodo_academico
        ]

    def listar_por_curso(self, curso_id: int) -> List[Seccion]:
        return [s for s in self._secciones.values() if s.curso_id == curso_id]

    def obtener_todos(self) -> List[Seccion]:
        return list(self._secciones.values())

    def actualizar(self, seccion: Seccion) -> Seccion:
        if seccion.seccion_id in self._secciones:
            self._secciones[seccion.seccion_id] = seccion
            return seccion
        raise ValueError(f"Seccion with id {seccion.seccion_id} not found.")

    def eliminar(self, seccion_id: int) -> None:
        if seccion_id in self._secciones:
            del self._secciones[seccion_id]
        else:
            raise ValueError(f"Seccion with id {seccion_id} not found.")


class InMemoryCalificacionRepository(CalificacionRepository):
    def __init__(self):
        self._calificaciones = {}
        self._next_id = 1
        # Store relationship: matricula_id -> calificacion_id
        self._matricula_calificacion = {}

    def guardar(self, calificacion: Calificacion) -> Calificacion:
        if not calificacion.calificacion_id:
            calificacion.calificacion_id = self._next_id
            self._next_id += 1
        self._calificaciones[calificacion.calificacion_id] = calificacion
        self._matricula_calificacion[calificacion.matricula_id] = (
            calificacion.calificacion_id
        )
        return calificacion

    def obtener_por_id(self, calificacion_id: int) -> Optional[Calificacion]:
        return self._calificaciones.get(calificacion_id)

    def obtener_por_matricula(self, matricula_id: int) -> Optional[Calificacion]:
        calificacion_id = self._matricula_calificacion.get(matricula_id)
        if calificacion_id:
            return self._calificaciones.get(calificacion_id)
        return None

    def obtener_cursos_aprobados(self, estudiante_id: int) -> List[int]:
        """
        Retorna lista de IDs de cursos aprobados por el estudiante.
        Para simplificar, retorna lista vacía (el estudiante no tiene historial).
        En una implementación real, se consultaría las calificaciones del estudiante
        y se filtrarían los cursos aprobados.
        """
        # TODO: Implementar lógica completa cuando se tenga relación entre
        # estudiante -> matriculas -> calificaciones -> cursos
        return []
