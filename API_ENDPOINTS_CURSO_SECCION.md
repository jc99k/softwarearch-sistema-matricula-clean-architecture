# Curso y Sección - API Endpoints

## Resumen de Implementación

Se han implementado completamente las siguientes capas siguiendo Clean Architecture:

### ✅ Capa de Dominio (Domain Layer)
- **Entidades**: `Curso`, `Seccion` (ya existían)
- **Repositorios**: Interfaces `CursoRepository`, `SeccionRepository` (ya existían)

### ✅ Capa de Infraestructura (Infrastructure Layer)
- **Repositorios In-Memory**:
  - `InMemoryCursoRepository` ✨ NUEVO
  - `InMemorySeccionRepository` ✨ NUEVO

### ✅ Capa de Aplicación (Application Layer)
- **Use Cases para Curso**: ✨ NUEVO
  - `CrearCursoUseCase`
  - `ObtenerCursoPorIdUseCase`
  - `ObtenerTodosLosCursosUseCase`
  - `ObtenerCursosPorCarreraUseCase`
  - `ActualizarCursoUseCase`
  - `EliminarCursoUseCase`

- **Use Cases para Sección**: ✨ NUEVO
  - `CrearSeccionUseCase`
  - `ObtenerSeccionPorIdUseCase`
  - `ObtenerTodasLasSeccionesUseCase`
  - `ObtenerSeccionesPorPeriodoUseCase`
  - `ObtenerSeccionesPorProfesorUseCase`
  - `ActualizarSeccionUseCase`
  - `EliminarSeccionUseCase`

### ✅ Capa de Adaptadores (Controllers)
- **Endpoints REST para Curso y Sección** ✨ NUEVO

---

## 📚 API Endpoints - CURSOS

### 1. Crear Curso
```http
POST /curso
Content-Type: application/json

{
  "carrera_id": 1,
  "codigo": "CS101",
  "nombre": "Introducción a la Programación",
  "creditos": 4,
  "nivel_semestre": 1,
  "descripcion": "Curso básico de programación"
}
```

**Response:** `201 Created`
```json
{
  "curso_id": 1,
  "carrera_id": 1,
  "codigo": {
    "valor": "CS101"
  },
  "nombre": "Introducción a la Programación",
  "creditos": {
    "valor": 4
  },
  "nivel_semestre": 1,
  "descripcion": "Curso básico de programación",
  "fecha_registro": "2025-01-10T10:30:00",
  "activo": true
}
```

### 2. Obtener Curso por ID
```http
GET /curso/{curso_id}
```

**Ejemplo:**
```bash
curl http://localhost:8000/curso/1
```

### 3. Obtener Todos los Cursos
```http
GET /cursos
```

**Ejemplo:**
```bash
curl http://localhost:8000/cursos
```

### 4. Obtener Cursos por Carrera
```http
GET /cursos/carrera/{carrera_id}
```

**Ejemplo:**
```bash
curl http://localhost:8000/cursos/carrera/1
```

### 5. Actualizar Curso
```http
PUT /curso/{curso_id}
Content-Type: application/json

{
  "carrera_id": 1,
  "codigo": "CS101",
  "nombre": "Programación I",
  "creditos": 5,
  "nivel_semestre": 1,
  "descripcion": "Curso actualizado"
}
```

### 6. Eliminar Curso
```http
DELETE /curso/{curso_id}
```

**Response:** `204 No Content`

---

## 🏫 API Endpoints - SECCIONES

### 1. Crear Sección
```http
POST /seccion
Content-Type: application/json

{
  "curso_id": 1,
  "profesor_id": 1,
  "codigo": "CS101-A",
  "capacidad_maxima": 30,
  "periodo_academico": "2025-1",
  "aula": "Lab A-201",
  "horario": "10:00-12:00",
  "dias": "Lun-Mie-Vie",
  "fecha_inicio": "2025-03-01",
  "fecha_fin": "2025-07-15"
}
```

**Response:** `201 Created`
```json
{
  "seccion_id": 1,
  "curso_id": 1,
  "profesor_id": 1,
  "codigo": "CS101-A",
  "capacidad_maxima": 30,
  "periodo_academico": {
    "valor": "2025-1"
  },
  "aula": "Lab A-201",
  "horario": "10:00-12:00",
  "dias": "Lun-Mie-Vie",
  "fecha_inicio": "2025-03-01",
  "fecha_fin": "2025-07-15",
  "fecha_registro": "2025-01-10T10:30:00",
  "activo": true,
  "_matriculas_actuales": 0
}
```

### 2. Obtener Sección por ID
```http
GET /seccion/{seccion_id}
```

**Ejemplo:**
```bash
curl http://localhost:8000/seccion/1
```

### 3. Obtener Todas las Secciones
```http
GET /secciones
```

### 4. Obtener Secciones por Período Académico
```http
GET /secciones/periodo/{periodo_academico}
```

**Ejemplo:**
```bash
curl http://localhost:8000/secciones/periodo/2025-1
```

### 5. Obtener Secciones por Profesor y Período
```http
GET /secciones/profesor/{profesor_id}/periodo/{periodo_academico}
```

**Ejemplo:**
```bash
curl "http://localhost:8000/secciones/profesor/1/periodo/2025-1"
```

### 6. Actualizar Sección
```http
PUT /seccion/{seccion_id}
Content-Type: application/json

{
  "curso_id": 1,
  "profesor_id": 1,
  "codigo": "CS101-A",
  "capacidad_maxima": 35,
  "periodo_academico": "2025-1",
  "aula": "Lab A-202",
  "horario": "14:00-16:00",
  "dias": "Lun-Mie-Vie",
  "fecha_inicio": "2025-03-01",
  "fecha_fin": "2025-07-15"
}
```

### 7. Eliminar Sección
```http
DELETE /seccion/{seccion_id}
```

**Response:** `204 No Content`

---

## 🚀 Cómo Probar

### 1. Iniciar el Servidor
```bash
python main.py
# o
uvicorn src.infrastructure.adapter.ins.controllers:app --reload
```

### 2. Acceder a la Documentación Interactiva
Abre tu navegador en: **http://localhost:8000/docs**

Verás dos nuevas secciones:
- **Cursos** - Con 6 endpoints
- **Secciones** - Con 7 endpoints

### 3. Flujo de Prueba Completo

#### Paso 1: Crear una Facultad
```bash
curl -X POST http://localhost:8000/facultad \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Facultad de Ingeniería",
    "descripcion": "Facultad de ciencias de ingeniería",
    "ubicacion": "Campus Central",
    "decano": "Dr. Juan Pérez"
  }'
```

#### Paso 2: Crear una Carrera
```bash
curl -X POST http://localhost:8000/carrera \
  -H "Content-Type: application/json" \
  -d '{
    "facultad_id": 1,
    "nombre": "Ingeniería de Sistemas",
    "duracion_semestres": 10,
    "descripcion": "Carrera de sistemas",
    "titulo_otorgado": "Ingeniero de Sistemas"
  }'
```

#### Paso 3: Crear un Curso ✨
```bash
curl -X POST http://localhost:8000/curso \
  -H "Content-Type: application/json" \
  -d '{
    "carrera_id": 1,
    "codigo": "IS101",
    "nombre": "Introducción a la Programación",
    "creditos": 4,
    "nivel_semestre": 1,
    "descripcion": "Fundamentos de programación"
  }'
```

#### Paso 4: Crear un Profesor
```bash
curl -X POST http://localhost:8000/profesor \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Carlos",
    "apellido": "Martínez",
    "dni": "87654321",
    "email": "carlos.martinez@universidad.edu",
    "telefono": "+51987654321",
    "especialidad": "Ciencias de la Computación",
    "titulo_academico": "Doctor en Computación"
  }'
```

#### Paso 5: Crear una Sección ✨
```bash
curl -X POST http://localhost:8000/seccion \
  -H "Content-Type: application/json" \
  -d '{
    "curso_id": 1,
    "profesor_id": 1,
    "codigo": "IS101-A",
    "capacidad_maxima": 30,
    "periodo_academico": "2025-1",
    "aula": "Lab A-201",
    "horario": "10:00-12:00",
    "dias": "Lun-Mie-Vie",
    "fecha_inicio": "2025-03-01",
    "fecha_fin": "2025-07-15"
  }'
```

#### Paso 6: Listar Cursos y Secciones
```bash
# Obtener todos los cursos
curl http://localhost:8000/cursos

# Obtener cursos por carrera
curl http://localhost:8000/cursos/carrera/1

# Obtener todas las secciones
curl http://localhost:8000/secciones

# Obtener secciones por período
curl http://localhost:8000/secciones/periodo/2025-1
```

---

## 🔗 Integración con Matrícula

Ahora que tienes Curso y Sección implementados, el endpoint de matrícula `/matricula` funcionará correctamente:

```bash
# Primero crear un estudiante
curl -X POST http://localhost:8000/estudiante \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Ana",
    "apellido": "García",
    "dni": "12345678",
    "email": "ana.garcia@estudiante.edu",
    "fecha_nacimiento": "2000-05-15",
    "telefono": "+51999888777",
    "direccion": "Av. Universitaria 123"
  }'

# Luego matricular al estudiante en una sección
curl -X POST http://localhost:8000/matricula \
  -H "Content-Type: application/json" \
  -d '{
    "estudiante_id": 1,
    "seccion_id": 1
  }'
```

Esto activará:
1. ✅ Validación de requisitos previos
2. ✅ Cálculo de costo basado en créditos
3. ✅ Publicación de evento a RabbitMQ
4. ✅ Envío de email de confirmación vía MailTrap

---

## 📊 Estructura de Tags en Swagger

La documentación interactiva ahora incluye:
- **Facultades** - 5 endpoints
- **Carreras** - 5 endpoints
- **Estudiantes** - 5 endpoints
- **Profesores** - 5 endpoints
- **Cursos** - 6 endpoints ✨ NUEVO
- **Secciones** - 7 endpoints ✨ NUEVO
- **Matrículas** - 1 endpoint

---

## 🎯 Validaciones Implementadas

### Curso
- ✅ Código de curso válido (CodigoCurso value object)
- ✅ Créditos mayor a 0 (Creditos value object)
- ✅ Nombre no vacío y máximo 100 caracteres
- ✅ Nivel de semestre mayor a 0

### Sección
- ✅ Código de sección válido (máximo 20 caracteres)
- ✅ Capacidad máxima mayor a 0
- ✅ Período académico válido (PeriodoAcademico value object)
- ✅ Fecha inicio anterior a fecha fin
- ✅ Control de cupos disponibles

---

## 🎨 Mejoras Implementadas

### En repositories_impl.py
- ✨ `InMemoryCursoRepository` con soporte para prerrequisitos
- ✨ `InMemorySeccionRepository` con filtros avanzados

### En use_cases.py
- ✨ 6 use cases para Curso (Create, Read, Update, Delete, List, List by Career)
- ✨ 7 use cases para Sección (Create, Read, Update, Delete, List, List by Period, List by Professor)

### En controllers.py
- ✨ Pydantic request models: `CursoRequest`, `SeccionRequest`
- ✨ 13 nuevos endpoints REST
- ✨ Integración completa con el sistema de matrícula
- ✨ Actualización de `matricular_estudiante_use_case` para usar repositorios reales

---

## 📝 Notas Importantes

1. **Repositorios In-Memory**: Los datos se pierden al reiniciar la aplicación. Para persistencia, implementar con SQLAlchemy u otro ORM.

2. **Calificaciones**: El repositorio de calificaciones aún no está implementado (`calificacion_repository=None`). Esto no afecta la creación de cursos y secciones, pero sí la validación de prerrequisitos en matrículas.

3. **Value Objects**: Los campos `codigo`, `creditos` y `periodo_academico` usan value objects del dominio, asegurando validación estricta.

4. **Clean Architecture**: La implementación sigue los principios de Clean Architecture con clara separación de capas.

---

## ✅ Resumen

Has obtenido una implementación completa de CRUD para Curso y Sección siguiendo Clean Architecture:

- ✅ 2 nuevas implementaciones de repositorio
- ✅ 13 nuevos use cases
- ✅ 13 nuevos endpoints REST
- ✅ Validaciones completas
- ✅ Integración con sistema de matrícula
- ✅ Documentación Swagger automática

¡Todo listo para usar! 🚀
