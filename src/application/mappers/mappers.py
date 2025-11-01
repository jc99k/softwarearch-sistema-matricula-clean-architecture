from src.application.dto.command.command import (
    ActualizarCarreraCommand,
    ActualizarCursoCommand,
    ActualizarEstudianteCommand,
    ActualizarFacultadCommand,
    ActualizarProfesorCommand,
    ActualizarSeccionCommand,
    CrearCarreraCommand,
    CrearCursoCommand,
    CrearEstudianteCommand,
    CrearFacultadCommand,
    CrearMatriculaCommand,
    CrearProfesorCommand,
    CrearSeccionCommand,
    RegistrarCalificacionCommand,
    RegistrarPagoCommand,
)
from src.application.dto.response.response import (
    CalificacionDTO,
    CarreraDTO,
    CursoDTO,
    EstudianteDTO,
    FacultadDTO,
    MatriculaDTO,
    PagoDTO,
    PrerrequisitoDTO,
    ProfesorDTO,
    SeccionDTO,
)
from src.domain.entities.calificacion import Calificacion
from src.domain.entities.carrera import Carrera
from src.domain.entities.curso import Curso
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.pago import Pago
from src.domain.entities.prerrequisito import Prerrequisito
from src.domain.entities.profesor import Profesor
from src.domain.entities.seccion import Seccion
from src.domain.value_objects.codigo_curso import CodigoCurso
from src.domain.value_objects.creditos import Creditos
from src.domain.value_objects.dni import DNI
from src.domain.value_objects.email import Email
from src.domain.value_objects.nota import Nota
from src.domain.value_objects.periodo_academico import PeriodoAcademico


class Mappers:
    @staticmethod
    def entity_to_dto(entity):
        if isinstance(entity, Calificacion):
            return CalificacionDTO(
                calificacion_id=entity.calificacion_id,
                matricula_id=entity.matricula_id,
                nota=entity.nota.valor if entity.nota else None,
                observacion=entity.observacion,
                fecha_registro=entity.fecha_registro,
            )
        if isinstance(entity, Carrera):
            return CarreraDTO(
                carrera_id=entity.carrera_id,
                facultad_id=entity.facultad_id,
                nombre=entity.nombre,
                duracion_semestres=entity.duracion_semestres,
                descripcion=entity.descripcion,
                titulo_otorgado=entity.titulo_otorgado,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
            )
        if isinstance(entity, Curso):
            return CursoDTO(
                curso_id=entity.curso_id,
                carrera_id=entity.carrera_id,
                codigo=entity.codigo.valor,
                nombre=entity.nombre,
                creditos=entity.creditos.valor,
                nivel_semestre=entity.nivel_semestre,
                descripcion=entity.descripcion,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
            )
        if isinstance(entity, Estudiante):
            return EstudianteDTO(
                estudiante_id=entity.estudiante_id,
                nombre=entity.nombre,
                apellido=entity.apellido,
                dni=entity.dni.valor,
                email=entity.email.valor,
                fecha_nacimiento=entity.fecha_nacimiento,
                telefono=entity.telefono,
                direccion=entity.direccion,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
            )
        if isinstance(entity, Facultad):
            return FacultadDTO(
                facultad_id=entity.facultad_id,
                nombre=entity.nombre,
                descripcion=entity.descripcion,
                ubicacion=entity.ubicacion,
                decano=entity.decano,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
            )
        if isinstance(entity, Matricula):
            return MatriculaDTO(
                matricula_id=entity.matricula_id,
                estudiante_id=entity.estudiante_id,
                seccion_id=entity.seccion_id,
                costo=entity.costo,
                fecha_matricula=entity.fecha_matricula,
                estado=entity.estado,
                metodo_pago=entity.metodo_pago,
                fecha_registro=entity.fecha_registro,
            )
        if isinstance(entity, Pago):
            return PagoDTO(
                pago_id=entity.pago_id,
                matricula_id=entity.matricula_id,
                monto=entity.monto,
                metodo_pago=entity.metodo_pago,
                fecha_pago=entity.fecha_pago,
                estado=entity.estado,
                referencia=entity.referencia,
                fecha_registro=entity.fecha_registro,
            )
        if isinstance(entity, Prerrequisito):
            return PrerrequisitoDTO(
                prerrequisito_id=entity.prerrequisito_id,
                curso_id=entity.curso_id,
                curso_req_id=entity.curso_req_id,
                fecha_registro=entity.fecha_registro,
            )
        if isinstance(entity, Profesor):
            return ProfesorDTO(
                profesor_id=entity.profesor_id,
                nombre=entity.nombre,
                apellido=entity.apellido,
                dni=entity.dni.valor,
                email=entity.email.valor,
                telefono=entity.telefono,
                especialidad=entity.especialidad,
                titulo_academico=entity.titulo_academico,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
            )
        if isinstance(entity, Seccion):
            return SeccionDTO(
                seccion_id=entity.seccion_id,
                curso_id=entity.curso_id,
                profesor_id=entity.profesor_id,
                codigo=entity.codigo,
                capacidad_maxima=entity.capacidad_maxima,
                periodo_academico=entity.periodo_academico.valor,
                aula=entity.aula,
                horario=entity.horario,
                dias=entity.dias,
                fecha_inicio=entity.fecha_inicio,
                fecha_fin=entity.fecha_fin,
                fecha_registro=entity.fecha_registro,
                activo=entity.activo,
                matriculas_actuales=entity._matriculas_actuales,
            )
        raise Exception(f"Cannot map entity of type {type(entity)}")

    @staticmethod
    def command_to_entity(command):
        if isinstance(command, RegistrarCalificacionCommand):
            return Calificacion(
                calificacion_id=None,
                matricula_id=command.matricula_id,
                nota=Nota(valor=command.nota),
                observacion=command.observacion,
            )
        if isinstance(command, CrearCarreraCommand):
            return Carrera(
                carrera_id=None,
                facultad_id=command.facultad_id,
                nombre=command.nombre,
                duracion_semestres=command.duracion_semestres,
                descripcion=command.descripcion,
                titulo_otorgado=command.titulo_otorgado,
            )
        if isinstance(command, CrearCursoCommand):
            return Curso(
                curso_id=None,
                carrera_id=command.carrera_id,
                codigo=CodigoCurso(valor=command.codigo),
                nombre=command.nombre,
                creditos=Creditos(valor=command.creditos),
                nivel_semestre=command.nivel_semestre,
                descripcion=command.descripcion,
            )
        if isinstance(command, CrearEstudianteCommand):
            return Estudiante(
                estudiante_id=None,
                nombre=command.nombre,
                apellido=command.apellido,
                dni=DNI(valor=command.dni),
                email=Email(valor=command.email),
                fecha_nacimiento=command.fecha_nacimiento,
                telefono=command.telefono,
                direccion=command.direccion,
            )
        if isinstance(command, CrearFacultadCommand):
            return Facultad(
                facultad_id=None,
                nombre=command.nombre,
                descripcion=command.descripcion,
                ubicacion=command.ubicacion,
                decano=command.decano,
            )
        if isinstance(command, CrearMatriculaCommand):
            return Matricula(
                matricula_id=None,
                estudiante_id=command.estudiante_id,
                seccion_id=command.seccion_id,
                costo=command.costo,
                metodo_pago=command.metodo_pago,
            )
        if isinstance(command, RegistrarPagoCommand):
            return Pago(
                pago_id=None,
                matricula_id=command.matricula_id,
                monto=command.monto,
                metodo_pago=command.metodo_pago,
                referencia=command.referencia,
            )
        if isinstance(command, CrearProfesorCommand):
            return Profesor(
                profesor_id=None,
                nombre=command.nombre,
                apellido=command.apellido,
                dni=DNI(valor=command.dni),
                email=Email(valor=command.email),
                telefono=command.telefono,
                especialidad=command.especialidad,
                titulo_academico=command.titulo_academico,
            )
        if isinstance(command, CrearSeccionCommand):
            return Seccion(
                seccion_id=None,
                curso_id=command.curso_id,
                profesor_id=command.profesor_id,
                codigo=command.codigo,
                capacidad_maxima=command.capacidad_maxima,
                periodo_academico=PeriodoAcademico(valor=command.periodo_academico),
                aula=command.aula,
                horario=command.horario,
                dias=command.dias,
                fecha_inicio=command.fecha_inicio,
                fecha_fin=command.fecha_fin,
            )
        raise Exception(f"Cannot map command of type {type(command)}")

    @staticmethod
    def update_entity_from_command(entity, command):
        if isinstance(command, ActualizarFacultadCommand):
            entity.nombre = command.nombre
            entity.descripcion = command.descripcion
            entity.ubicacion = command.ubicacion
            entity.decano = command.decano
            return entity
        if isinstance(command, ActualizarCarreraCommand):
            entity.facultad_id = command.facultad_id
            entity.nombre = command.nombre
            entity.duracion_semestres = command.duracion_semestres
            entity.descripcion = command.descripcion
            entity.titulo_otorgado = command.titulo_otorgado
            return entity
        if isinstance(command, ActualizarCursoCommand):
            entity.carrera_id = command.carrera_id
            entity.codigo = CodigoCurso(valor=command.codigo)
            entity.nombre = command.nombre
            entity.creditos = Creditos(valor=command.creditos)
            entity.nivel_semestre = command.nivel_semestre
            entity.descripcion = command.descripcion
            return entity
        if isinstance(command, ActualizarEstudianteCommand):
            entity.nombre = command.nombre
            entity.apellido = command.apellido
            entity.dni = DNI(valor=command.dni)
            entity.email = Email(valor=command.email)
            entity.fecha_nacimiento = command.fecha_nacimiento
            entity.telefono = command.telefono
            entity.direccion = command.direccion
            return entity
        if isinstance(command, ActualizarProfesorCommand):
            entity.nombre = command.nombre
            entity.apellido = command.apellido
            entity.dni = DNI(valor=command.dni)
            entity.email = Email(valor=command.email)
            entity.telefono = command.telefono
            entity.especialidad = command.especialidad
            entity.titulo_academico = command.titulo_academico
            return entity
        if isinstance(command, ActualizarSeccionCommand):
            entity.curso_id = command.curso_id
            entity.profesor_id = command.profesor_id
            entity.codigo = command.codigo
            entity.capacidad_maxima = command.capacidad_maxima
            entity.periodo_academico = PeriodoAcademico(valor=command.periodo_academico)
            entity.aula = command.aula
            entity.horario = command.horario
            entity.dias = command.dias
            entity.fecha_inicio = command.fecha_inicio
            entity.fecha_fin = command.fecha_fin
            return entity
        raise Exception(f"Cannot map command of type {type(command)}")
