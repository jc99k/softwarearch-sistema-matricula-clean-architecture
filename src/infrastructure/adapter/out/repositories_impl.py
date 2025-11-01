# src/infrastructure/adapter/out/repositories_impl.py
from typing import List, Optional

from src.application.port.out.repositories import MatriculaRepository
from src.domain.entities.carrera import Carrera
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.profesor import Profesor
from src.domain.repositories.carrera import CarreraRepository
from src.domain.repositories.estudiante import EstudianteRepository
from src.domain.repositories.facultad import FacultadRepository
from src.domain.repositories.profesor import ProfesorRepository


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
