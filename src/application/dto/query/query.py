from pydantic import BaseModel


class GetFacultadByIdQuery(BaseModel):
    facultad_id: int


class GetFacultadesQuery(BaseModel):
    page: int = 1
    page_size: int = 10


class GetCarreraByIdQuery(BaseModel):
    carrera_id: int


class GetCarrerasByFacultadQuery(BaseModel):
    facultad_id: int
    page: int = 1
    page_size: int = 10


class GetCursoByIdQuery(BaseModel):
    curso_id: int


class GetCursosByCarreraQuery(BaseModel):
    carrera_id: int
    page: int = 1
    page_size: int = 10


class GetEstudianteByIdQuery(BaseModel):
    estudiante_id: int


class GetEstudiantesQuery(BaseModel):
    page: int = 1
    page_size: int = 10


class GetProfesorByIdQuery(BaseModel):
    profesor_id: int


class GetProfesoresQuery(BaseModel):
    page: int = 1
    page_size: int = 10


class GetSeccionByIdQuery(BaseModel):
    seccion_id: int


class GetSeccionesByCursoQuery(BaseModel):
    curso_id: int
    page: int = 1
    page_size: int = 10


class GetMatriculaByIdQuery(BaseModel):
    matricula_id: int


class GetMatriculasByEstudianteQuery(BaseModel):
    estudiante_id: int
    page: int = 1
    page_size: int = 10


class GetCalificacionByIdQuery(BaseModel):
    calificacion_id: int


class GetCalificacionesByMatriculaQuery(BaseModel):
    matricula_id: int
    page: int = 1
    page_size: int = 10


class GetPagoByIdQuery(BaseModel):
    pago_id: int


class GetPagosByMatriculaQuery(BaseModel):
    matricula_id: int
    page: int = 1
    page_size: int = 10
