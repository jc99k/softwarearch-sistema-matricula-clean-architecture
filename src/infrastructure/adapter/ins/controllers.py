# src/infrastructure/adapter/in/controllers.py
from datetime import date
from typing import Optional

from fastapi import FastAPI
from fastapi.exceptions import HTTPException
from pydantic import BaseModel

from src.application.port.ins.use_cases import (
    ActualizarCarreraCommand,
    ActualizarCarreraUseCase,
    ActualizarEstudianteCommand,
    ActualizarEstudianteUseCase,
    ActualizarFacultadCommand,
    ActualizarFacultadUseCase,
    ActualizarProfesorCommand,
    ActualizarProfesorUseCase,
    CrearCarreraCommand,
    CrearCarreraUseCase,
    CrearEstudianteCommand,
    CrearEstudianteUseCase,
    CrearFacultadCommand,
    CrearFacultadUseCase,
    CrearProfesorCommand,
    CrearProfesorUseCase,
    EliminarCarreraUseCase,
    EliminarEstudianteUseCase,
    EliminarFacultadUseCase,
    EliminarProfesorUseCase,
    MatricularEstudianteCommand,
    MatricularEstudianteUseCase,
    ObtenerCarreraPorIdUseCase,
    ObtenerEstudiantePorIdUseCase,
    ObtenerFacultadPorIdUseCase,
    ObtenerProfesorPorIdUseCase,
    ObtenerTodasLasCarrerasUseCase,
    ObtenerTodasLasFacultadesUseCase,
    ObtenerTodosLosEstudiantesUseCase,
    ObtenerTodosLosProfesoresUseCase,
)
from src.domain.entities.carrera import Carrera
from src.domain.entities.estudiante import Estudiante
from src.domain.entities.facultad import Facultad
from src.domain.entities.matricula import Matricula
from src.domain.entities.profesor import Profesor
from src.domain.services.matricula import MatriculaService
from src.infrastructure.adapter.out.repositories_impl import (
    InMemoryCarreraRepository,
    InMemoryEstudianteRepository,
    InMemoryFacultadRepository,
    InMemoryMatriculaRepository,
    InMemoryProfesorRepository,
)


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
# In a real app, other repositories would be initialized here as well
# For simplicity, we pass None for the other repositories
matricular_estudiante_use_case = MatricularEstudianteUseCase(
    matricula_repository=matricula_repository,
    estudiante_repository=estudiante_repository,  # Replace with a real repository
    seccion_repository=None,  # Replace with a real repository
    curso_repository=None,  # Replace with a real repository
    calificacion_repository=None,  # Replace with a real repository
    matricula_service=matricula_service,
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
        # In a real app, the use case would handle finding the other entities
        # and would be injected with real repository implementations.
        # Here we are simplifying because we passed None for other repos.
        # A real implementation would require the full dependency tree.
        matricula = matricular_estudiante_use_case.execute(command)
        return matricula
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # Catch-all for other potential errors
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {e}"
        )
