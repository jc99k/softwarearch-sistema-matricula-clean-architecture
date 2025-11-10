# src/infrastructure/adapter/in/controllers.py
from datetime import date
from typing import Optional
import logging

from fastapi import FastAPI
from fastapi.exceptions import HTTPException
from pydantic import BaseModel

from src.application.port.ins.use_cases import (
    ActualizarCarreraCommand,
    ActualizarCarreraUseCase,
    ActualizarCursoUseCase,
    ActualizarEstudianteCommand,
    ActualizarEstudianteUseCase,
    ActualizarFacultadCommand,
    ActualizarFacultadUseCase,
    ActualizarProfesorCommand,
    ActualizarProfesorUseCase,
    ActualizarSeccionUseCase,
    CrearCarreraCommand,
    CrearCarreraUseCase,
    CrearCursoUseCase,
    CrearCursoCommand,
    CrearEstudianteCommand,
    CrearEstudianteUseCase,
    CrearFacultadCommand,
    CrearFacultadUseCase,
    CrearProfesorCommand,
    CrearProfesorUseCase,
    CrearSeccionUseCase,
    CrearSeccionCommand,
    EliminarCarreraUseCase,
    EliminarCursoUseCase,
    EliminarEstudianteUseCase,
    EliminarFacultadUseCase,
    EliminarProfesorUseCase,
    EliminarSeccionUseCase,
    MatricularEstudianteCommand,
    MatricularEstudianteUseCase,
    ObtenerCarreraPorIdUseCase,
    ObtenerCursoPorIdUseCase,
    ObtenerCursosPorCarreraUseCase,
    ObtenerEstudiantePorIdUseCase,
    ObtenerFacultadPorIdUseCase,
    ObtenerProfesorPorIdUseCase,
    ObtenerSeccionPorIdUseCase,
    ObtenerSeccionesPorPeriodoUseCase,
    ObtenerSeccionesPorProfesorUseCase,
    ObtenerTodasLasCarrerasUseCase,
    ObtenerTodasLasFacultadesUseCase,
    ObtenerTodasLasSeccionesUseCase,
    ObtenerTodosLosCursosUseCase,
    ObtenerTodosLosEstudiantesUseCase,
    ObtenerTodosLosProfesoresUseCase,
)
from src.domain.entities.carrera import Carrera
from src.domain.entities.curso import Curso
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.profesor import Profesor
from src.domain.entities.seccion import Seccion
from src.domain.services.matricula import MatriculaService
from src.infrastructure.adapter.out.repositories_impl import (
    InMemoryCalificacionRepository,
    InMemoryCarreraRepository,
    InMemoryCursoRepository,
    InMemoryEstudianteRepository,
    InMemoryFacultadRepository,
    InMemoryMatriculaRepository,
    InMemoryProfesorRepository,
    InMemorySeccionRepository,
)
from src.infrastructure.adapter.out.rabbitmq_broker import RabbitMQBroker
from src.infrastructure.config import Config

logger = logging.getLogger(__name__)


# Pydantic model for the request body
class MatriculaRequest(BaseModel):
    estudiante_id: int
    seccion_id: int


class FacultadRequest(BaseModel):
    nombre: str
    descripcion: Optional[str]
    ubicacion: Optional[str]
    decano: Optional[str]


class EstudianteRequest(BaseModel):
    nombre: str
    apellido: str
    dni: str
    email: str
    fecha_nacimiento: date
    telefono: Optional[str] = None
    direccion: Optional[str] = None


class CarreraRequest(BaseModel):
    facultad_id: int
    nombre: str
    duracion_semestres: int
    descripcion: Optional[str] = None
    titulo_otorgado: Optional[str] = None


class ProfesorRequest(BaseModel):
    nombre: str
    apellido: str
    dni: str
    email: str
    telefono: Optional[str] = None
    especialidad: Optional[str] = None
    titulo_academico: Optional[str] = None


class CursoRequest(BaseModel):
    carrera_id: int
    codigo: str
    nombre: str
    creditos: int
    nivel_semestre: int
    descripcion: Optional[str] = None


class SeccionRequest(BaseModel):
    curso_id: int
    profesor_id: int
    codigo: str
    capacidad_maxima: int
    periodo_academico: str
    aula: Optional[str] = None
    horario: Optional[str] = None
    dias: Optional[str] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None


# This is a simplified setup. In a real application, you would use dependency injection.
app = FastAPI(
    title="Sistema Académico API",
    description="API para la gestión de matrículas.",
    version="1.0.0",
)

# In a real app, you would use a more robust dependency injection system
# For now, we initialize dependencies globally for simplicity
matricula_repository = InMemoryMatriculaRepository()
facultad_repository = InMemoryFacultadRepository()
matricula_service = MatriculaService()
estudiante_repository = InMemoryEstudianteRepository()
carrera_repository = InMemoryCarreraRepository()
profesor_repository = InMemoryProfesorRepository()
curso_repository = InMemoryCursoRepository()
seccion_repository = InMemorySeccionRepository()
calificacion_repository = InMemoryCalificacionRepository()

# Initialize RabbitMQ message broker
try:
    message_broker = RabbitMQBroker(
        host=Config.RABBITMQ_HOST,
        port=Config.RABBITMQ_PORT,
        username=Config.RABBITMQ_USERNAME,
        password=Config.RABBITMQ_PASSWORD,
        virtual_host=Config.RABBITMQ_VIRTUAL_HOST,
    )
    logger.info("RabbitMQ broker initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize RabbitMQ broker: {e}")
    logger.warning("Application will continue without message queue functionality")
    message_broker = None

# Initialize use cases
matricular_estudiante_use_case = MatricularEstudianteUseCase(
    matricula_repository=matricula_repository,
    estudiante_repository=estudiante_repository,
    seccion_repository=seccion_repository,
    curso_repository=curso_repository,
    calificacion_repository=calificacion_repository,
    profesor_repository=profesor_repository,
    matricula_service=matricula_service,
    message_broker=message_broker,
)
crear_facultad_use_case = CrearFacultadUseCase(facultad_repository=facultad_repository)
obtener_facultad_por_id_use_case = ObtenerFacultadPorIdUseCase(
    facultad_repository=facultad_repository
)
obtener_todas_las_facultades_use_case = ObtenerTodasLasFacultadesUseCase(
    facultad_repository=facultad_repository
)
actualizar_facultad_use_case = ActualizarFacultadUseCase(
    facultad_repository=facultad_repository
)
eliminar_facultad_use_case = EliminarFacultadUseCase(
    facultad_repository=facultad_repository
)

crear_estudiante_use_case = CrearEstudianteUseCase(
    estudiante_repository=estudiante_repository
)
obtener_estudiante_por_id_use_case = ObtenerEstudiantePorIdUseCase(
    estudiante_repository=estudiante_repository
)
obtener_todos_los_estudiantes_use_case = ObtenerTodosLosEstudiantesUseCase(
    estudiante_repository=estudiante_repository
)
actualizar_estudiante_use_case = ActualizarEstudianteUseCase(
    estudiante_repository=estudiante_repository
)
eliminar_estudiante_use_case = EliminarEstudianteUseCase(
    estudiante_repository=estudiante_repository
)

crear_carrera_use_case = CrearCarreraUseCase(carrera_repository=carrera_repository)
obtener_carrera_por_id_use_case = ObtenerCarreraPorIdUseCase(
    carrera_repository=carrera_repository
)
obtener_todas_las_carreras_use_case = ObtenerTodasLasCarrerasUseCase(
    carrera_repository=carrera_repository
)
actualizar_carrera_use_case = ActualizarCarreraUseCase(
    carrera_repository=carrera_repository
)
eliminar_carrera_use_case = EliminarCarreraUseCase(
    carrera_repository=carrera_repository
)

crear_profesor_use_case = CrearProfesorUseCase(profesor_repository=profesor_repository)
obtener_profesor_por_id_use_case = ObtenerProfesorPorIdUseCase(
    profesor_repository=profesor_repository
)
obtener_todos_los_profesores_use_case = ObtenerTodosLosProfesoresUseCase(
    profesor_repository=profesor_repository
)
actualizar_profesor_use_case = ActualizarProfesorUseCase(
    profesor_repository=profesor_repository
)
eliminar_profesor_use_case = EliminarProfesorUseCase(
    profesor_repository=profesor_repository
)

crear_curso_use_case = CrearCursoUseCase(curso_repository=curso_repository)
obtener_curso_por_id_use_case = ObtenerCursoPorIdUseCase(
    curso_repository=curso_repository
)
obtener_todos_los_cursos_use_case = ObtenerTodosLosCursosUseCase(
    curso_repository=curso_repository
)
obtener_cursos_por_carrera_use_case = ObtenerCursosPorCarreraUseCase(
    curso_repository=curso_repository
)
actualizar_curso_use_case = ActualizarCursoUseCase(curso_repository=curso_repository)
eliminar_curso_use_case = EliminarCursoUseCase(curso_repository=curso_repository)

crear_seccion_use_case = CrearSeccionUseCase(seccion_repository=seccion_repository)
obtener_seccion_por_id_use_case = ObtenerSeccionPorIdUseCase(
    seccion_repository=seccion_repository
)
obtener_todas_las_secciones_use_case = ObtenerTodasLasSeccionesUseCase(
    seccion_repository=seccion_repository
)
obtener_secciones_por_periodo_use_case = ObtenerSeccionesPorPeriodoUseCase(
    seccion_repository=seccion_repository
)
obtener_secciones_por_profesor_use_case = ObtenerSeccionesPorProfesorUseCase(
    seccion_repository=seccion_repository
)
actualizar_seccion_use_case = ActualizarSeccionUseCase(
    seccion_repository=seccion_repository
)
eliminar_seccion_use_case = EliminarSeccionUseCase(seccion_repository=seccion_repository)


@app.post("/facultad", response_model=Facultad, status_code=201, tags=["Facultades"])
def crear_facultad(request: FacultadRequest):
    """
    Crea una nueva facultad.
    """
    command = CrearFacultadCommand(
        nombre=request.nombre,
        descripcion=request.descripcion,
        ubicacion=request.ubicacion,
        decano=request.decano,
    )
    try:
        facultad = crear_facultad_use_case.execute(command)
        return facultad
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # Catch-all for other potential errors
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/facultad/{facultad_id}",
    response_model=Facultad,
    status_code=200,
    tags=["Facultades"],
)
def obtener_facultad_por_id(facultad_id: int):
    """
    Obtiene una facultad por su ID.
    """
    try:
        facultad = obtener_facultad_por_id_use_case.execute(facultad_id)
        if not facultad:
            raise HTTPException(status_code=404, detail="Facultad no encontrada")
        return facultad
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/facultades", response_model=list[Facultad], status_code=200, tags=["Facultades"]
)
def obtener_todas_las_facultades():
    """
    Obtiene todas las facultades.
    """
    try:
        facultades = obtener_todas_las_facultades_use_case.execute()
        return facultades
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put(
    "/facultad/{facultad_id}",
    response_model=Facultad,
    status_code=200,
    tags=["Facultades"],
)
def actualizar_facultad(facultad_id: int, request: FacultadRequest):
    """
    Actualiza una facultad.
    """
    command = ActualizarFacultadCommand(
        facultad_id=facultad_id,
        nombre=request.nombre,
        descripcion=request.descripcion,
        ubicacion=request.ubicacion,
        decano=request.decano,
    )
    try:
        facultad = actualizar_facultad_use_case.execute(command)
        return facultad
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete(
    "/facultad/{facultad_id}",
    status_code=204,
    tags=["Facultades"],
)
def eliminar_facultad(facultad_id: int):
    """
    Elimina una facultad.
    """
    try:
        eliminar_facultad_use_case.execute(facultad_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.post(
    "/estudiante", response_model=Estudiante, status_code=201, tags=["Estudiantes"]
)
def crear_estudiante(request: EstudianteRequest):
    """
    Crea un nuevo estudiante.
    """
    command = CrearEstudianteCommand(
        nombre=request.nombre,
        apellido=request.apellido,
        dni=request.dni,
        email=request.email,
        fecha_nacimiento=request.fecha_nacimiento,
        telefono=request.telefono,
        direccion=request.direccion,
    )
    try:
        estudiante = crear_estudiante_use_case.execute(command)
        return estudiante
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/estudiante/{estudiante_id}",
    response_model=Estudiante,
    status_code=200,
    tags=["Estudiantes"],
)
def obtener_estudiante_por_id(estudiante_id: int):
    """
    Obtiene un estudiante por su ID.
    """
    try:
        estudiante = obtener_estudiante_por_id_use_case.execute(estudiante_id)
        if not estudiante:
            raise HTTPException(status_code=404, detail="Estudiante no encontrado")
        return estudiante
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/estudiantes",
    response_model=list[Estudiante],
    status_code=200,
    tags=["Estudiantes"],
)
def obtener_todos_los_estudiantes():
    """
    Obtiene todos los estudiantes.
    """
    try:
        estudiantes = obtener_todos_los_estudiantes_use_case.execute()
        return estudiantes
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put(
    "/estudiante/{estudiante_id}",
    response_model=Estudiante,
    status_code=200,
    tags=["Estudiantes"],
)
def actualizar_estudiante(estudiante_id: int, request: EstudianteRequest):
    """
    Actualiza un estudiante.
    """
    command = ActualizarEstudianteCommand(
        estudiante_id=estudiante_id,
        nombre=request.nombre,
        apellido=request.apellido,
        dni=request.dni,
        email=request.email,
        fecha_nacimiento=request.fecha_nacimiento,
        telefono=request.telefono,
        direccion=request.direccion,
    )
    try:
        estudiante = actualizar_estudiante_use_case.execute(command)
        return estudiante
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete(
    "/estudiante/{estudiante_id}",
    status_code=204,
    tags=["Estudiantes"],
)
def eliminar_estudiante(estudiante_id: int):
    """
    Elimina un estudiante.
    """
    try:
        eliminar_estudiante_use_case.execute(estudiante_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.post("/carrera", response_model=Carrera, status_code=201, tags=["Carreras"])
def crear_carrera(request: CarreraRequest):
    """
    Crea una nueva carrera.
    """
    command = CrearCarreraCommand(
        facultad_id=request.facultad_id,
        nombre=request.nombre,
        duracion_semestres=request.duracion_semestres,
        descripcion=request.descripcion,
        titulo_otorgado=request.titulo_otorgado,
    )
    try:
        carrera = crear_carrera_use_case.execute(command)
        return carrera
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/carrera/{carrera_id}",
    response_model=Carrera,
    status_code=200,
    tags=["Carreras"],
)
def obtener_carrera_por_id(carrera_id: int):
    """
    Obtiene una carrera por su ID.
    """
    try:
        carrera = obtener_carrera_por_id_use_case.execute(carrera_id)
        if not carrera:
            raise HTTPException(status_code=404, detail="Carrera no encontrada")
        return carrera
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get("/carreras", response_model=list[Carrera], status_code=200, tags=["Carreras"])
def obtener_todas_las_carreras():
    """
    Obtiene todas las carreras.
    """
    try:
        carreras = obtener_todas_las_carreras_use_case.execute()
        return carreras
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put(
    "/carrera/{carrera_id}",
    response_model=Carrera,
    status_code=200,
    tags=["Carreras"],
)
def actualizar_carrera(carrera_id: int, request: CarreraRequest):
    """
    Actualiza una carrera.
    """
    command = ActualizarCarreraCommand(
        carrera_id=carrera_id,
        facultad_id=request.facultad_id,
        nombre=request.nombre,
        duracion_semestres=request.duracion_semestres,
        descripcion=request.descripcion,
        titulo_otorgado=request.titulo_otorgado,
    )
    try:
        carrera = actualizar_carrera_use_case.execute(command)
        return carrera
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete(
    "/carrera/{carrera_id}",
    status_code=204,
    tags=["Carreras"],
)
def eliminar_carrera(carrera_id: int):
    """
    Elimina una carrera.
    """
    try:
        eliminar_carrera_use_case.execute(carrera_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.post("/profesor", response_model=Profesor, status_code=201, tags=["Profesores"])
def crear_profesor(request: ProfesorRequest):
    """
    Crea un nuevo profesor.
    """
    command = CrearProfesorCommand(
        nombre=request.nombre,
        apellido=request.apellido,
        dni=request.dni,
        email=request.email,
        telefono=request.telefono,
        especialidad=request.especialidad,
        titulo_academico=request.titulo_academico,
    )
    try:
        profesor = crear_profesor_use_case.execute(command)
        return profesor
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/profesor/{profesor_id}",
    response_model=Profesor,
    status_code=200,
    tags=["Profesores"],
)
def obtener_profesor_por_id(profesor_id: int):
    """
    Obtiene un profesor por su ID.
    """
    try:
        profesor = obtener_profesor_por_id_use_case.execute(profesor_id)
        if not profesor:
            raise HTTPException(status_code=404, detail="Profesor no encontrado")
        return profesor
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/profesores", response_model=list[Profesor], status_code=200, tags=["Profesores"]
)
def obtener_todos_los_profesores():
    """
    Obtiene todos los profesores.
    """
    try:
        profesores = obtener_todos_los_profesores_use_case.execute()
        return profesores
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put(
    "/profesor/{profesor_id}",
    response_model=Profesor,
    status_code=200,
    tags=["Profesores"],
)
def actualizar_profesor(profesor_id: int, request: ProfesorRequest):
    """
    Actualiza un profesor.
    """
    command = ActualizarProfesorCommand(
        profesor_id=profesor_id,
        nombre=request.nombre,
        apellido=request.apellido,
        dni=request.dni,
        email=request.email,
        telefono=request.telefono,
        especialidad=request.especialidad,
        titulo_academico=request.titulo_academico,
    )
    try:
        profesor = actualizar_profesor_use_case.execute(command)
        return profesor
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete(
    "/profesor/{profesor_id}",
    status_code=204,
    tags=["Profesores"],
)
def eliminar_profesor(profesor_id: int):
    """
    Elimina un profesor.
    """
    try:
        eliminar_profesor_use_case.execute(profesor_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.post("/matricula", response_model=Matricula, status_code=201, tags=["Matrículas"])
def matricular_estudiante(request: MatriculaRequest):
    """
    Crea una nueva matrícula para un estudiante en una sección.
    """
    command = MatricularEstudianteCommand(
        estudiante_id=request.estudiante_id,
        seccion_id=request.seccion_id,
    )
    try:
        matricula = matricular_estudiante_use_case.execute(command)
        return matricula
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


# ============================================================================
# CURSO ENDPOINTS
# ============================================================================


@app.post("/curso", response_model=Curso, status_code=201, tags=["Cursos"])
def crear_curso(request: CursoRequest):
    """
    Crea un nuevo curso.
    """
    command = CrearCursoCommand(
        carrera_id=request.carrera_id,
        codigo=request.codigo,
        nombre=request.nombre,
        creditos=request.creditos,
        nivel_semestre=request.nivel_semestre,
        descripcion=request.descripcion,
    )
    try:
        curso = crear_curso_use_case.execute(command)
        return curso
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get("/curso/{curso_id}", response_model=Curso, status_code=200, tags=["Cursos"])
def obtener_curso_por_id(curso_id: int):
    """
    Obtiene un curso por su ID.
    """
    try:
        curso = obtener_curso_por_id_use_case.execute(curso_id)
        return curso
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get("/cursos", response_model=list[Curso], status_code=200, tags=["Cursos"])
def obtener_todos_los_cursos():
    """
    Obtiene todos los cursos.
    """
    try:
        cursos = obtener_todos_los_cursos_use_case.execute()
        return cursos
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/cursos/carrera/{carrera_id}",
    response_model=list[Curso],
    status_code=200,
    tags=["Cursos"],
)
def obtener_cursos_por_carrera(carrera_id: int):
    """
    Obtiene todos los cursos de una carrera específica.
    """
    try:
        cursos = obtener_cursos_por_carrera_use_case.execute(carrera_id)
        return cursos
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put("/curso/{curso_id}", response_model=Curso, status_code=200, tags=["Cursos"])
def actualizar_curso(curso_id: int, request: CursoRequest):
    """
    Actualiza un curso.
    """
    command = ActualizarCursoCommand(
        curso_id=curso_id,
        carrera_id=request.carrera_id,
        codigo=request.codigo,
        nombre=request.nombre,
        creditos=request.creditos,
        nivel_semestre=request.nivel_semestre,
        descripcion=request.descripcion,
    )
    try:
        curso = actualizar_curso_use_case.execute(command)
        return curso
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete("/curso/{curso_id}", status_code=204, tags=["Cursos"])
def eliminar_curso(curso_id: int):
    """
    Elimina un curso.
    """
    try:
        eliminar_curso_use_case.execute(curso_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


# ============================================================================
# SECCION ENDPOINTS
# ============================================================================


@app.post("/seccion", response_model=Seccion, status_code=201, tags=["Secciones"])
def crear_seccion(request: SeccionRequest):
    """
    Crea una nueva sección de curso.
    """
    command = CrearSeccionCommand(
        curso_id=request.curso_id,
        profesor_id=request.profesor_id,
        codigo=request.codigo,
        capacidad_maxima=request.capacidad_maxima,
        periodo_academico=request.periodo_academico,
        aula=request.aula,
        horario=request.horario,
        dias=request.dias,
        fecha_inicio=request.fecha_inicio,
        fecha_fin=request.fecha_fin,
    )
    try:
        seccion = crear_seccion_use_case.execute(command)
        return seccion
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/seccion/{seccion_id}", response_model=Seccion, status_code=200, tags=["Secciones"]
)
def obtener_seccion_por_id(seccion_id: int):
    """
    Obtiene una sección por su ID.
    """
    try:
        seccion = obtener_seccion_por_id_use_case.execute(seccion_id)
        return seccion
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/secciones", response_model=list[Seccion], status_code=200, tags=["Secciones"]
)
def obtener_todas_las_secciones():
    """
    Obtiene todas las secciones.
    """
    try:
        secciones = obtener_todas_las_secciones_use_case.execute()
        return secciones
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/secciones/periodo/{periodo_academico}",
    response_model=list[Seccion],
    status_code=200,
    tags=["Secciones"],
)
def obtener_secciones_por_periodo(periodo_academico: str):
    """
    Obtiene todas las secciones de un período académico específico.
    """
    try:
        secciones = obtener_secciones_por_periodo_use_case.execute(periodo_academico)
        return secciones
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.get(
    "/secciones/profesor/{profesor_id}/periodo/{periodo_academico}",
    response_model=list[Seccion],
    status_code=200,
    tags=["Secciones"],
)
def obtener_secciones_por_profesor(profesor_id: int, periodo_academico: str):
    """
    Obtiene todas las secciones asignadas a un profesor en un período específico.
    """
    try:
        secciones = obtener_secciones_por_profesor_use_case.execute(
            profesor_id, periodo_academico
        )
        return secciones
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.put(
    "/seccion/{seccion_id}", response_model=Seccion, status_code=200, tags=["Secciones"]
)
def actualizar_seccion(seccion_id: int, request: SeccionRequest):
    """
    Actualiza una sección.
    """
    command = ActualizarSeccionCommand(
        seccion_id=seccion_id,
        curso_id=request.curso_id,
        profesor_id=request.profesor_id,
        codigo=request.codigo,
        capacidad_maxima=request.capacidad_maxima,
        periodo_academico=request.periodo_academico,
        aula=request.aula,
        horario=request.horario,
        dias=request.dias,
        fecha_inicio=request.fecha_inicio,
        fecha_fin=request.fecha_fin,
    )
    try:
        seccion = actualizar_seccion_use_case.execute(command)
        return seccion
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )


@app.delete("/seccion/{seccion_id}", status_code=204, tags=["Secciones"])
def eliminar_seccion(seccion_id: int):
    """
    Elimina una sección.
    """
    try:
        eliminar_seccion_use_case.execute(seccion_id)
        return
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )
