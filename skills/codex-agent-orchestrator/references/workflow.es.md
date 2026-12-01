# Flujo de trabajo

[English](workflow.md)

El diagrama muestra el reparto de fábrica. Las [preferencias](preferences.es.md) permiten elegir otro modelo y esfuerzo para cada fase.

```mermaid
flowchart TD
    Entrada(["Encargo"]) --> Triaje{"Astra High<br/>Recepción y triaje"}
    Triaje -->|Extracción acotada| Lectura["Luna High<br/>Localiza y extrae"]
    Triaje -->|Trabajo acotado| Rutina["Sol Medium<br/>Edita, documenta o comprueba"]
    Triaje -->|Decisión de diseño| Plan["Astra High<br/>Define alcance y regresiones"]
    Lectura --> Entrega(["Entrega del coordinador"])
    Rutina --> Entrega
    Plan -->|Especificación| Reparto{"¿Partes independientes?"}
    Reparto -->|Acoplado o pequeño| Unico["Un agente Sol Medium"]
    Reparto -->|Sí| ParteA["Sol Medium<br/>Alcance A"]
    Reparto -->|Sí| ParteB["Sol Medium<br/>Alcance B"]
    Unico --> Integracion["El coordinador reúne el candidato<br/>Ejecuta una vez las evals comunes"]
    ParteA --> Integracion
    ParteB --> Integracion
    Integracion -->|Diff integrado y evidencia| Revision["Astra High<br/>Revisa y dicta el veredicto"]
    Revision -->|Hallazgo| Correccion["El mismo responsable intenta corregirlo"]
    ParteA -.->|Bloqueo| Correccion
    ParteB -.->|Bloqueo| Correccion
    Unico -.->|Bloqueo| Correccion
    Correccion -->|Resuelto| Integracion
    Correccion -->|Persiste el mismo bloqueo| Alto["Sol High asume el ámbito afectado"]
    Alto -->|Resuelto| Integracion
    Alto -->|Bloqueado| Entrega
    Revision -.->|Cambia el contrato| Plan
    Revision -->|Aceptado o bloqueado| Entrega
```

El coordinador comparte decisiones y rutas a la evidencia y espera los resultados de los agentes. Si el encargo pasa a otro chat, registra el siguiente paso al cerrar cada fase. [Plantilla del registro](task-record.es.md).

## Trabajo en paralelo

1. Divide el trabajo tras resolver las decisiones necesarias. Las lecturas de fuentes independientes pueden ejecutarse juntas. La implementación puede ir en paralelo cuando cada agente puede entregar sin depender del resultado de otro y los alcances de escritura son distintos. Asigna un único responsable a los archivos compartidos, los derivados y las pruebas que escriben en un entorno común, o ejecútalos en orden.
2. El coordinador asigna a cada agente el resultado, los archivos, el checkout y las comprobaciones locales. Comparte checkout solo cuando las escrituras separadas sean seguras. Usa worktrees distintos desde la misma base si hace falta aislar cambios o pruebas. Lanza los agentes antes de esperar e indica a cada uno que la delegación se queda en un solo nivel. Ajusta el número de agentes a las plazas disponibles y al coste de coordinación.
3. Cada agente devuelve el diff o la ruta del resultado, las comprobaciones y los bloqueos. Si detecta una dependencia o un solape, lo comunica y deja de escribir en los archivos afectados. El coordinador resuelve la dependencia o ordena el trabajo.
4. Recoge los resultados requeridos y reúne el checkout integrado dentro del alcance autorizado. Asigna una vez la documentación y las evals comunes. Envía a revisión el diff integrado y los resultados de ese checkout. Devuelve cada hallazgo al mismo responsable para un intento de corrección. Si persiste el mismo bloqueo de implementación y se puede reproducir, detén las escrituras del responsable anterior y traspasa ese ámbito a Sol High. Repite las comprobaciones afectadas sobre el conjunto.

Si la documentación lleva fecha, el coordinador aporta la fecha efectiva y su fuente. El responsable de documentación verifica la fecha en las notas, el changelog y los metadatos aplicables antes de regenerar los derivados.
