from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Generic, List, Optional, TypeVar

from pydantic import BaseModel, Field


class EstadoMatricula(Enum):
    PENDIENTE = "PENDIENTE"
    PAGADO = "PAGADO"
    ANULADO = "ANULADO"
    COMPLETADO = "COMPLETADO"


class EstadoPago(Enum):
    PENDIENTE = "PENDIENTE"
    PROCESADO = "PROCESADO"
    RECHAZADO = "RECHAZADO"


class CalificacionDTO(BaseModel):
    calificacion_id: Optional[int] = None
    matricula_id: int
    nota: Optional[Decimal] = Field(None, ge=0, le=20)
    observacion: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)

    class Config:
        orm_mode = True


class CarreraDTO(BaseModel):
    carrera_id: Optional[int] = None
    facultad_id: int
    nombre: str = Field(..., max_length=100)
    duracion_semestres: int = Field(..., gt=0)
    descripcion: Optional[str] = None
    titulo_otorgado: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True

    class Config:
        orm_mode = True


class CursoDTO(BaseModel):
    curso_id: Optional[int] = None
    carrera_id: int
    codigo: str = Field(..., max_length=20)
    nombre: str = Field(..., max_length=100)
    creditos: int = Field(..., gt=0)
    nivel_semestre: int = Field(..., gt=0)
    descripcion: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True

    class Config:
        orm_mode = True


class EstudianteDTO(BaseModel):
    estudiante_id: Optional[int] = None
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    fecha_nacimiento: date
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True

    class Config:
        orm_mode = True


class FacultadDTO(BaseModel):
    facultad_id: Optional[int] = None
    nombre: str = Field(..., max_length=100)
    descripcion: Optional[str] = None
    ubicacion: Optional[str] = None
    decano: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True

    class Config:
        orm_mode = True


class MatriculaDTO(BaseModel):
    matricula_id: Optional[int] = None
    estudiante_id: int
    seccion_id: int
    costo: Decimal = Field(..., ge=0)
    fecha_matricula: date = Field(default_factory=date.today)
    estado: EstadoMatricula = EstadoMatricula.PENDIENTE
    metodo_pago: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)

    class Config:
        orm_mode = True


class PagoDTO(BaseModel):
    pago_id: Optional[int] = None
    matricula_id: int
    monto: Decimal = Field(..., gt=0)
    metodo_pago: str
    fecha_pago: date = Field(default_factory=date.today)
    estado: EstadoPago = EstadoPago.PROCESADO
    referencia: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)

    class Config:
        orm_mode = True


class PrerrequisitoDTO(BaseModel):
    prerrequisito_id: Optional[int] = None
    curso_id: int
    curso_req_id: int
    fecha_registro: datetime = Field(default_factory=datetime.now)

    class Config:
        orm_mode = True


class ProfesorDTO(BaseModel):
    profesor_id: Optional[int] = None
    nombre: str = Field(..., max_length=50)
    apellido: str = Field(..., max_length=50)
    dni: str = Field(..., max_length=20)
    email: str
    telefono: Optional[str] = None
    especialidad: Optional[str] = None
    titulo_academico: Optional[str] = None
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True

    class Config:
        orm_mode = True


class SeccionDTO(BaseModel):
    seccion_id: Optional[int] = None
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
    fecha_registro: datetime = Field(default_factory=datetime.now)
    activo: bool = True
    matriculas_actuales: int = 0

    class Config:
        orm_mode = True


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    page: int
    page_size: int
    total: int
    items: List[T]


class FacultadResponse(FacultadDTO):
    pass


class CarreraResponse(CarreraDTO):
    pass


class CursoResponse(CursoDTO):
    pass


class EstudianteResponse(EstudianteDTO):
    pass


class ProfesorResponse(ProfesorDTO):
    pass


class SeccionResponse(SeccionDTO):
    pass


class MatriculaResponse(MatriculaDTO):
    pass


class CalificacionResponse(CalificacionDTO):
    pass


class PagoResponse(PagoDTO):
    pass


class PrerrequisitoResponse(PrerrequisitoDTO):
    pass
