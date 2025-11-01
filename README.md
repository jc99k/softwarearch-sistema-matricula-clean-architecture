# Sistema Académico

Este proyecto implementa un sistema académico utilizando FastAPI, siguiendo una arquitectura limpia (Clean Architecture).

## Endpoints de la API

La API expone los siguientes grupos de endpoints:

*   **Facultades:** CRUD completo para la gestión de facultades.
*   **Estudiantes:** CRUD completo para la gestión de estudiantes.
*   **Carreras:** CRUD completo para la gestión de carreras.
*   **Profesores:** CRUD completo para la gestión de profesores.
*   **Matrículas:** Creación de matrículas para estudiantes en secciones.

## Documentación de la API (OpenAPI/Swagger UI)

Una vez que la aplicación esté corriendo, puedes acceder a la documentación interactiva de la API (Swagger UI) en:

`http://127.0.0.1:8000/docs`

Aquí podrás ver todos los endpoints disponibles, sus parámetros, modelos de respuesta y probar las llamadas a la API directamente desde el navegador.

## Cómo Ejecutar el Proyecto

Sigue estos pasos para levantar el servidor de la API:

1.  **Clonar el repositorio:**
    ```bash
    git clone git@github.com:jc99k/softwarearch-sistema-matricula-clean-architecture.git
    cd softwarearch-sistema-matricula-clean-architecture
    ```

2.  **Crear y activar un entorno virtual (recomendado):**
    ```bash
    uv init
    uv venv --python 3.11
    source .venv/bin/activate  # En Linux/macOS
    ```

3.  **Instalar dependencias:**
    ```bash
    uv sync
    ```

4.  **Ejecutar la aplicación con Uvicorn:**
    ```bash
    uvicorn src.infrastructure.adapter.ins.controllers:app --reload
    ```

    Esto iniciará el servidor de desarrollo de FastAPI. La opción `--reload` permite que el servidor se reinicie automáticamente al detectar cambios en el código.

    Alternativamente, si tienes un archivo `main.py` en la raíz del proyecto que usa `uvicorn.run(app, host="0.0.0.0", port=8000)`, puedes ejecutarlo con:

    ```bash
    python main.py
    ```

    La API estará disponible en `http://127.0.0.1:8000`.
    
    La documentacion de API estará disponible en `http://127.0.0.1:8000/docs`.

## Estructura del Proyecto

El proyecto sigue una arquitectura limpia, organizada de la siguiente manera:

*   **`src/application/`**: Contiene los casos de uso (use cases) y los DTOs (Data Transfer Objects) para la comunicación entre capas.
*   **`src/domain/`**: Define las entidades del dominio, los repositorios (interfaces) y los servicios de dominio.
*   **`src/infrastructure/`**: Implementa los adaptadores para la infraestructura, como los controladores de la API (entrada) y las implementaciones de los repositorios (salida).

---
