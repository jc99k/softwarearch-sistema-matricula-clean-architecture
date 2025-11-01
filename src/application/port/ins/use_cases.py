# src/application/port/in/use_cases.py
from dataclasses import dataclass
from decimal import Decimal

from src.application.dto.command.command import (
    ActualizarCarreraCommand,
    ActualizarEstudianteCommand,
    ActualizarProfesorCommand,
    CrearCarreraCommand,
    CrearEstudianteCommand,
    CrearProfesorCommand,
)
from src.application.port.out.repositories import MatriculaRepository
from src.domain.entities.carrera import Carrera
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.profesor import Profesor
from src.domain.repositories.calificacion import CalificacionRepository
from src.domain.repositories.carrera import CarreraRepository
from src.domain.repositories.curso import CursoRepository
from src.domain.repositories.estudiante import EstudianteRepository
from src.domain.repositories.facultad import FacultadRepository
from src.domain.repositories.profesor import ProfesorRepository
from src.domain.repositories.seccion import SeccionRepository
from src.domain.services.matricula import MatriculaService
from src.domain.value_objects.dni import DNI
from src.domain.value_objects.email import Email


@dataclass
class MatricularEstudianteCommand:
    estudiante_id: int
    seccion_id: int


@dataclass
class CrearFacultadCommand:
    nombre: str
    descripcion: str
    ubicacion: str
    decano: str


class CrearFacultadUseCase:
    def __init__(self, facultad_repository: FacultadRepository):
        self.facultad_repository = facultad_repository

    def execute(self, command: CrearFacultadCommand) -> Facultad:
        facultad = Facultad(
            facultad_id=None,
            nombre=command.nombre,
            descripcion=command.descripcion,
            ubicacion=command.ubicacion,
            decano=command.decano,
        )
        return self.facultad_repository.guardar(facultad)


@dataclass
class ActualizarFacultadCommand:
    facultad_id: int
    nombre: str
    descripcion: str
    ubicacion: str
    decano: str


class ObtenerFacultadPorIdUseCase:
    def __init__(self, facultad_repository: FacultadRepository):
        self.facultad_repository = facultad_repository

    def execute(self, facultad_id: int) -> Facultad:
        return self.facultad_repository.obtener_por_id(facultad_id)


class ObtenerTodasLasFacultadesUseCase:
    def __init__(self, facultad_repository: FacultadRepository):
        self.facultad_repository = facultad_repository

    def execute(self) -> list[Facultad]:
        return self.facultad_repository.obtener_todos()


class ActualizarFacultadUseCase:
    def __init__(self, facultad_repository: FacultadRepository):
        self.facultad_repository = facultad_repository

    def execute(self, command: ActualizarFacultadCommand) -> Facultad:
        facultad = self.facultad_repository.obtener_por_id(command.facultad_id)
        if not facultad:
            raise ValueError("Facultad no encontrada")
        facultad.nombre = command.nombre
        facultad.descripcion = command.descripcion
        facultad.ubicacion = command.ubicacion
        facultad.decano = command.decano
        return self.facultad_repository.actualizar(facultad)


class EliminarFacultadUseCase:
    def __init__(self, facultad_repository: FacultadRepository):
        self.facultad_repository = facultad_repository

    def execute(self, facultad_id: int) -> None:
        return self.facultad_repository.eliminar(facultad_id)


class CrearEstudianteUseCase:
    def __init__(self, estudiante_repository: EstudianteRepository):
        self.estudiante_repository = estudiante_repository

    def execute(self, command: CrearEstudianteCommand) -> Estudiante:
        estudiante = Estudiante(
            estudiante_id=None,
            nombre=command.nombre,
            apellido=command.apellido,
            dni=DNI(command.dni),
            email=Email(command.email),
            fecha_nacimiento=command.fecha_nacimiento,
            telefono=command.telefono,
            direccion=command.direccion,
        )
        return self.estudiante_repository.guardar(estudiante)


class ObtenerEstudiantePorIdUseCase:
    def __init__(self, estudiante_repository: EstudianteRepository):
        self.estudiante_repository = estudiante_repository

    def execute(self, estudiante_id: int) -> Estudiante:
        return self.estudiante_repository.obtener_por_id(estudiante_id)


class ObtenerTodosLosEstudiantesUseCase:
    def __init__(self, estudiante_repository: EstudianteRepository):
        self.estudiante_repository = estudiante_repository

    def execute(self) -> list[Estudiante]:
        return self.estudiante_repository.obtener_todos()


class ActualizarEstudianteUseCase:
    def __init__(self, estudiante_repository: EstudianteRepository):
        self.estudiante_repository = estudiante_repository

    def execute(self, command: ActualizarEstudianteCommand) -> Estudiante:
        estudiante = self.estudiante_repository.obtener_por_id(command.estudiante_id)
        if not estudiante:
            raise ValueError("Estudiante no encontrado")
        estudiante.nombre = command.nombre
        estudiante.apellido = command.apellido
        estudiante.dni = DNI(command.dni)
        estudiante.email = Email(command.email)
        estudiante.fecha_nacimiento = command.fecha_nacimiento
        estudiante.telefono = command.telefono
        estudiante.direccion = command.direccion
        return self.estudiante_repository.actualizar(estudiante)


class EliminarEstudianteUseCase:
    def __init__(self, estudiante_repository: EstudianteRepository):
        self.estudiante_repository = estudiante_repository

    def execute(self, estudiante_id: int) -> None:
        return self.estudiante_repository.eliminar(estudiante_id)


class CrearCarreraUseCase:
    def __init__(self, carrera_repository: CarreraRepository):
        self.carrera_repository = carrera_repository

    def execute(self, command: CrearCarreraCommand) -> Carrera:
        carrera = Carrera(
            carrera_id=None,
            facultad_id=command.facultad_id,
            nombre=command.nombre,
            duracion_semestres=command.duracion_semestres,
            descripcion=command.descripcion,
            titulo_otorgado=command.titulo_otorgado,
        )
        return self.carrera_repository.guardar(carrera)


class ObtenerCarreraPorIdUseCase:
    def __init__(self, carrera_repository: CarreraRepository):
        self.carrera_repository = carrera_repository

    def execute(self, carrera_id: int) -> Carrera:
        return self.carrera_repository.obtener_por_id(carrera_id)


class ObtenerTodasLasCarrerasUseCase:
    def __init__(self, carrera_repository: CarreraRepository):
        self.carrera_repository = carrera_repository

    def execute(self) -> list[Carrera]:
        return self.carrera_repository.obtener_todos()


class ActualizarCarreraUseCase:
    def __init__(self, carrera_repository: CarreraRepository):
        self.carrera_repository = carrera_repository

    def execute(self, command: ActualizarCarreraCommand) -> Carrera:
        carrera = self.carrera_repository.obtener_por_id(command.carrera_id)
        if not carrera:
            raise ValueError("Carrera no encontrada")
        carrera.facultad_id = command.facultad_id
        carrera.nombre = command.nombre
        carrera.duracion_semestres = command.duracion_semestres
        carrera.descripcion = command.descripcion
        carrera.titulo_otorgado = command.titulo_otorgado
        return self.carrera_repository.actualizar(carrera)


class EliminarCarreraUseCase:
    def __init__(self, carrera_repository: CarreraRepository):
        self.carrera_repository = carrera_repository

    def execute(self, carrera_id: int) -> None:
        return self.carrera_repository.eliminar(carrera_id)


class CrearProfesorUseCase:
    def __init__(self, profesor_repository: ProfesorRepository):
        self.profesor_repository = profesor_repository

    def execute(self, command: CrearProfesorCommand) -> Profesor:
        profesor = Profesor(
            profesor_id=None,
            nombre=command.nombre,
            apellido=command.apellido,
            dni=DNI(command.dni),
            email=Email(command.email),
            telefono=command.telefono,
            especialidad=command.especialidad,
            titulo_academico=command.titulo_academico,
        )
        return self.profesor_repository.guardar(profesor)


class ObtenerProfesorPorIdUseCase:
    def __init__(self, profesor_repository: ProfesorRepository):
        self.profesor_repository = profesor_repository

    def execute(self, profesor_id: int) -> Profesor:
        return self.profesor_repository.obtener_por_id(profesor_id)


class ObtenerTodosLosProfesoresUseCase:
    def __init__(self, profesor_repository: ProfesorRepository):
        self.profesor_repository = profesor_repository

    def execute(self) -> list[Profesor]:
        return self.profesor_repository.obtener_todos()


class ActualizarProfesorUseCase:
    def __init__(self, profesor_repository: ProfesorRepository):
        self.profesor_repository = profesor_repository

    def execute(self, command: ActualizarProfesorCommand) -> Profesor:
        profesor = self.profesor_repository.obtener_por_id(command.profesor_id)
        if not profesor:
            raise ValueError("Profesor no encontrado")
        profesor.nombre = command.nombre
        profesor.apellido = command.apellido
        profesor.dni = DNI(command.dni)
        profesor.email = Email(command.email)
        profesor.telefono = command.telefono
        profesor.especialidad = command.especialidad
        profesor.titulo_academico = command.titulo_academico
        return self.profesor_repository.actualizar(profesor)


class EliminarProfesorUseCase:
    def __init__(self, profesor_repository: ProfesorRepository):
        self.profesor_repository = profesor_repository

    def execute(self, profesor_id: int) -> None:
        return self.profesor_repository.eliminar(profesor_id)


class MatricularEstudianteUseCase:
    def __init__(
        self,
        matricula_repository: MatriculaRepository,
        estudiante_repository: EstudianteRepository,
        seccion_repository: SeccionRepository,
        curso_repository: CursoRepository,
        calificacion_repository: CalificacionRepository,
        matricula_service: MatriculaService,
    ):
        self.matricula_repository = matricula_repository
        self.estudiante_repository = estudiante_repository
        self.seccion_repository = seccion_repository
        self.curso_repository = curso_repository
        self.calificacion_repository = calificacion_repository
        self.matricula_service = matricula_service

    def execute(self, command: MatricularEstudianteCommand) -> Matricula:
        estudiante = self.estudiante_repository.obtener_por_id(command.estudiante_id)
        if not estudiante:
            raise ValueError("Estudiante no encontrado")

        seccion = self.seccion_repository.obtener_por_id(command.seccion_id)
        if not seccion:
            raise ValueError("Sección no encontrada")

        curso = self.curso_repository.obtener_por_id(seccion.curso_id)
        if not curso:
            raise ValueError("Curso no encontrado")

        prerrequisitos = self.curso_repository.obtener_prerrequisitos(curso.curso_id)

        # Assuming obtener_cursos_aprobados returns a list of curso_id
        historial_aprobados = self.calificacion_repository.obtener_cursos_aprobados(
            estudiante.estudiante_id
        )

        if not self.matricula_service.puede_matricularse(
            estudiante, seccion, prerrequisitos, historial_aprobados
        ):
            raise ValueError("El estudiante no cumple los requisitos para matricularse")

        costo = self.matricula_service.calcular_costo_base(curso)

        nueva_matricula = Matricula(
            matricula_id=None,
            estudiante_id=estudiante.estudiante_id,
            seccion_id=seccion.seccion_id,
            costo=Decimal(costo),
        )

        return self.matricula_repository.guardar(nueva_matricula)
