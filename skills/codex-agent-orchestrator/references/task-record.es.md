# Registro de tarea

[English](task-record.md)

Usa un Markdown por tarea cuando pueda pasar a otro chat, tenga hitos o necesite un punto de reanudación. Reutiliza el registro del proyecto si ya cumple esa función. Si hace falta crear uno, usa `.codex-agent-orchestrator/<id>.md` en un espacio de trabajo persistente y autorizado. Prefiere una ubicación fuera del worktree de implementación si está disponible. Mantén el registro local salvo que el usuario pida versionarlo o compartirlo.

Crea el registro al conocer el alcance y el checkout. Actualízalo al cerrar cada fase y cuando haya un bloqueo o un hallazgo. Anota la última fase completada y el siguiente paso. Incluye la base, el candidato probado y las rutas a la evidencia. Para reutilizar evidencia con cambios locales, guarda una huella reproducible del diff y de los archivos nuevos relevantes. Deja los logs completos y las credenciales en sus ubicaciones autorizadas.

Si hay trabajo en paralelo, registra cada encargo, su responsable, la configuración efectiva, el checkout, el resultado y si está integrado. Si escalas un encargo, anota el bloqueo pendiente, el intento de corrección y el nuevo responsable. Al retomar, reutiliza los resultados vigentes y continúa el trabajo pendiente o las comprobaciones del conjunto.

## Retomar

1. Abre el registro indicado. Si solo tienes el ID, busca en el espacio de trabajo del proyecto. Si hay varias coincidencias, pide la ruta.
2. Comprueba el repositorio, el worktree y el candidato frente al registro. Si cambió alguna entrada, repite las comprobaciones afectadas. Conserva los cambios locales existentes.
3. Continúa por el paso pendiente. Reutiliza las especificaciones, evals y veredictos aplicables. Si queda una corrección, vuelve al implementador, repite las evals afectadas y pasa la evidencia nueva al revisor. En otro chat, abre los roles necesarios con el reparto efectivo y los criterios guardados. Si solo falta entregar y la aceptación sigue vigente, entrega el resultado.
4. Actualiza el mismo archivo y comunica su ruta.

## Plantilla

```markdown
# <ID> — <título>

- Objetivo y alcance autorizado:
- Repositorio y worktree:
- Commit base:
- Rama, HEAD y estado local probado:
- Fecha de actualización y fecha efectiva de la documentación, si aplica:
- Última fase completada:
- Próximo paso o bloqueo:

## Especificación

- Criterios de aceptación y regresiones:

## Evidencia

- Cambios y rutas:
- Evals, comandos, resultados y candidato probado:
- Veredicto y hallazgos de revisión, si aplica:

## Decisiones y pendientes

- Encargos en paralelo y estado de integración, si aplica:
-
```
