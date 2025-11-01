from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


# Facultad
class CrearFacultadCommand(BaseModel):
    nombre: str = Field(..., max_length=100)
    descripcion: Optional[str] = None
    ubicacion: Optional[str] = None
    decano: Optional[str] = None


class ActualizarFacultadCommand(BaseModel):
    facultad_id: int
    nombre: str = Field(..., max_length=100)
    descripcion: Optional[str] = None
    ubicacion: Optional[str] = None
    decano: Optional[str] = None


# Carrera
class CrearCarreraCommand(BaseModel):
    facultad_id: int
    nombre: str = Field(..., max_length=100)
    duracion_semestres: int = Field(..., gt=0)
    descripcion: Optional[str] = None
    titulo_otorgado: Optional[str] = None


class ActualizarCarreraCommand(BaseModel):
    carrera_id: int
    facultad_id: int
    nombre: str = Field(..., max_length=100)
    duracion_semestres: int = Field(..., gt=0)
    descripcion: Optional[str] = None
    titulo_otorgado: Optional[str] = None


# Curso
class CrearCursoCommand(BaseModel):
    carrera_id: int
    codigo: str = Field(..., max_length=20)
    nombre: str = Field(..., max_length=100)
    creditos: int = Field(..., gt=0)
    nivel_semestre: int = Field(..., gt=0)
    descripcion: Optional[str] = None


class ActualizarCursoCommand(BaseModel):
    curso_id: int
    carrera_id: int
    codigo: str = Field(..., max_length=20)
    nombre: str = Field(..., max_length=100)
    creditos: int = Field(..., gt=0)
    nivel_semestre: int = Field(..., gt=0)
    descripcion: Optional[str] = None


# Estudiante
class CrearEstudianteCommand(BaseModel):
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    fecha_nacimiento: date
    telefono: Optional[str] = None
    direccion: Optional[str] = None


class ActualizarEstudianteCommand(BaseModel):
    estudiante_id: int
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    fecha_nacimiento: date
    telefono: Optional[str] = None
    direccion: Optional[str] = None


# Profesor
class CrearProfesorCommand(BaseModel):
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    telefono: Optional[str] = None
    especialidad: Optional[str] = None
    titulo_academico: Optional[str] = None


class ActualizarProfesorCommand(BaseModel):
    profesor_id: int
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    telefono: Optional[str] = None
    especialidad: Optional[str] = None
    titulo_academico: Optional[str] = None


# Seccion
class CrearSeccionCommand(BaseModel):
    curso_id: int
    profesor_id: int
    codigo: str = Field(..., max_length=20)
    capacidad_maxima: int = Field(..., gt=0)
    periodo_academico: str = Field(..., max_length=20)
    aula: Optional[str] = None
    horario: Optional[str] = None
    dias: Optional[str] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None


class ActualizarSeccionCommand(BaseModel):
    seccion_id: int
    curso_id: int
    profesor_id: int
    codigo: str = Field(..., max_length=20)
    capacidad_maxima: int = Field(..., gt=0)
    periodo_academico: str = Field(..., max_length=20)
    aula: Optional[str] = None
    horario: Optional[str] = None
    dias: Optional[str] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None


# Matricula
class CrearMatriculaCommand(BaseModel):
    estudiante_id: int
    seccion_id: int
    costo: Decimal = Field(..., ge=0)
    metodo_pago: Optional[str] = None


# Calificacion
class RegistrarCalificacionCommand(BaseModel):
    matricula_id: int
    nota: Decimal = Field(..., ge=0, le=20)
    observacion: Optional[str] = None


# Pago
class RegistrarPagoCommand(BaseModel):
    matricula_id: int
    monto: Decimal = Field(..., gt=0)
    metodo_pago: str
    referencia: Optional[str] = None
