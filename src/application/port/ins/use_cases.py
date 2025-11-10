# src/application/port/in/use_cases.py
from dataclasses import dataclass
from decimal import Decimal
import logging

from src.application.dto.command.command import (
    ActualizarCarreraCommand,
    ActualizarCursoCommand,
    ActualizarEstudianteCommand,
    ActualizarProfesorCommand,
    ActualizarSeccionCommand,
    CrearCarreraCommand,
    CrearCursoCommand,
    CrearEstudianteCommand,
    CrearProfesorCommand,
    CrearSeccionCommand,
)
from src.application.port.out.repositories import MatriculaRepository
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
from src.domain.services.matricula import MatriculaService
from src.domain.services.message_broker import IMessageBroker
from src.domain.events.matricula_events import MatriculaCreatedEvent
from src.domain.value_objects.codigo_curso import CodigoCurso
from src.domain.value_objects.creditos import Creditos
from src.domain.value_objects.dni import DNI
from src.domain.value_objects.email import Email
from src.domain.value_objects.periodo_academico import PeriodoAcademico

logger = logging.getLogger(__name__)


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
        profesor_repository: ProfesorRepository,
        matricula_service: MatriculaService,
        message_broker: IMessageBroker,
    ):
        self.matricula_repository = matricula_repository
        self.estudiante_repository = estudiante_repository
        self.seccion_repository = seccion_repository
        self.curso_repository = curso_repository
        self.calificacion_repository = calificacion_repository
        self.profesor_repository = profesor_repository
        self.matricula_service = matricula_service
        self.message_broker = message_broker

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

        profesor = self.profesor_repository.obtener_por_id(seccion.profesor_id)
        if not profesor:
            raise ValueError("Profesor no encontrado")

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

        # Save matricula to repository
        matricula_guardada = self.matricula_repository.guardar(nueva_matricula)

        # Publish event to message broker (RabbitMQ)
        try:
            event = MatriculaCreatedEvent(
                matricula_id=matricula_guardada.matricula_id,
                estudiante_id=estudiante.estudiante_id,
                estudiante_nombre=f"{estudiante.nombre} {estudiante.apellido}",
                estudiante_email=estudiante.email.valor,
                seccion_id=seccion.seccion_id,
                curso_nombre=curso.nombre,
                curso_codigo=curso.codigo.valor,
                seccion_codigo=seccion.codigo,
                profesor_nombre=f"{profesor.nombre} {profesor.apellido}",
                costo=matricula_guardada.costo,
                periodo_academico=seccion.periodo_academico.valor,
                fecha_matricula=matricula_guardada.fecha_matricula,
                horario="",  # TODO: Add schedule information if available
            )

            success = self.message_broker.publish_event(
                queue_name="matricula_events",
                message=event.to_dict(),
            )

            if success:
                logger.info(f"Enrollment event published for matricula_id={matricula_guardada.matricula_id}")
            else:
                logger.error(f"Failed to publish enrollment event for matricula_id={matricula_guardada.matricula_id}")

        except Exception as e:
            # Log error but don't fail the enrollment
            logger.error(f"Error publishing enrollment event: {e}")

        return matricula_guardada


# ============================================================================
# CURSO USE CASES
# ============================================================================


class CrearCursoUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self, command: CrearCursoCommand) -> Curso:
        # Create value objects
        codigo = CodigoCurso(command.codigo)
        creditos = Creditos(command.creditos)

        # Create curso entity
        nuevo_curso = Curso(
            curso_id=None,
            carrera_id=command.carrera_id,
            codigo=codigo,
            nombre=command.nombre,
            creditos=creditos,
            nivel_semestre=command.nivel_semestre,
            descripcion=command.descripcion,
        )

        return self.curso_repository.guardar(nuevo_curso)


class ObtenerCursoPorIdUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self, curso_id: int) -> Curso:
        curso = self.curso_repository.obtener_por_id(curso_id)
        if not curso:
            raise ValueError(f"Curso with id {curso_id} not found")
        return curso


class ObtenerTodosLosCursosUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self) -> list[Curso]:
        return self.curso_repository.obtener_todos()


class ObtenerCursosPorCarreraUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self, carrera_id: int) -> list[Curso]:
        return self.curso_repository.listar_por_carrera(carrera_id)


class ActualizarCursoUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self, command: ActualizarCursoCommand) -> Curso:
        # Verify curso exists
        curso_existente = self.curso_repository.obtener_por_id(command.curso_id)
        if not curso_existente:
            raise ValueError(f"Curso with id {command.curso_id} not found")

        # Create value objects
        codigo = CodigoCurso(command.codigo)
        creditos = Creditos(command.creditos)

        # Create updated curso
        curso_actualizado = Curso(
            curso_id=command.curso_id,
            carrera_id=command.carrera_id,
            codigo=codigo,
            nombre=command.nombre,
            creditos=creditos,
            nivel_semestre=command.nivel_semestre,
            descripcion=command.descripcion,
            fecha_registro=curso_existente.fecha_registro,
            activo=curso_existente.activo,
        )

        return self.curso_repository.actualizar(curso_actualizado)


class EliminarCursoUseCase:
    def __init__(self, curso_repository: CursoRepository):
        self.curso_repository = curso_repository

    def execute(self, curso_id: int) -> None:
        return self.curso_repository.eliminar(curso_id)


# ============================================================================
# SECCION USE CASES
# ============================================================================


class CrearSeccionUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, command: CrearSeccionCommand) -> Seccion:
        # Create value objects
        periodo = PeriodoAcademico(command.periodo_academico)

        # Create seccion entity
        nueva_seccion = Seccion(
            seccion_id=None,
            curso_id=command.curso_id,
            profesor_id=command.profesor_id,
            codigo=command.codigo,
            capacidad_maxima=command.capacidad_maxima,
            periodo_academico=periodo,
            aula=command.aula,
            horario=command.horario,
            dias=command.dias,
            fecha_inicio=command.fecha_inicio,
            fecha_fin=command.fecha_fin,
        )

        return self.seccion_repository.guardar(nueva_seccion)


class ObtenerSeccionPorIdUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, seccion_id: int) -> Seccion:
        seccion = self.seccion_repository.obtener_por_id(seccion_id)
        if not seccion:
            raise ValueError(f"Seccion with id {seccion_id} not found")
        return seccion


class ObtenerTodasLasSeccionesUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self) -> list[Seccion]:
        return self.seccion_repository.obtener_todos()


class ObtenerSeccionesPorPeriodoUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, periodo_academico: str) -> list[Seccion]:
        return self.seccion_repository.listar_por_periodo(periodo_academico)


class ObtenerSeccionesPorProfesorUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, profesor_id: int, periodo_academico: str) -> list[Seccion]:
        return self.seccion_repository.listar_por_profesor(
            profesor_id, periodo_academico
        )


class ActualizarSeccionUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, command: ActualizarSeccionCommand) -> Seccion:
        # Verify seccion exists
        seccion_existente = self.seccion_repository.obtener_por_id(command.seccion_id)
        if not seccion_existente:
            raise ValueError(f"Seccion with id {command.seccion_id} not found")

        # Create value objects
        periodo = PeriodoAcademico(command.periodo_academico)

        # Create updated seccion
        seccion_actualizada = Seccion(
            seccion_id=command.seccion_id,
            curso_id=command.curso_id,
            profesor_id=command.profesor_id,
            codigo=command.codigo,
            capacidad_maxima=command.capacidad_maxima,
            periodo_academico=periodo,
            aula=command.aula,
            horario=command.horario,
            dias=command.dias,
            fecha_inicio=command.fecha_inicio,
            fecha_fin=command.fecha_fin,
            fecha_registro=seccion_existente.fecha_registro,
            activo=seccion_existente.activo,
        )

        return self.seccion_repository.actualizar(seccion_actualizada)


class EliminarSeccionUseCase:
    def __init__(self, seccion_repository: SeccionRepository):
        self.seccion_repository = seccion_repository

    def execute(self, seccion_id: int) -> None:
        return self.seccion_repository.eliminar(seccion_id)
