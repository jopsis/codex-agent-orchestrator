# Preferencias de modelo y razonamiento

[English](preferences.md)

## Prompts

> $codex-agent-orchestrator Guarda Sol 6.2 Ultra para planificación y revisión.

> $codex-agent-orchestrator Muéstrame el reparto de modelos.

> $codex-agent-orchestrator Restablece el reparto de fábrica para revisión.

Para restablecer todas las fases, pide restaurar todo el reparto de fábrica. Si el ajuste es para una sola tarea, inclúyelo en el encargo. Las preferencias guardadas se aplican a tareas futuras y tienen prioridad sobre los valores de la versión. Elige el modelo y el esfuerzo del chat principal en Codex. La 1.5 propone GPT-6.2 Astra High para coordinar y usa el chat activo para planificar y revisar cuando coinciden los ajustes de esas fases.

## Fases y valores de fábrica

| Fase | Clave | Valor de fábrica |
|---|---|---|
| Extracción de solo lectura | `extraction` | `gpt-6-luna` · `high` |
| Trabajo rutinario | `routine` | `gpt-6.2-sol` · `medium` |
| Planificación | `planning` | `gpt-6.2-astra` · `high` |
| Implementación y primera corrección | `implementation` | `gpt-6.2-sol` · `medium` |
| Documentación de la ruta completa | `documentation` | Hereda la configuración efectiva de implementación |
| Evals de la ruta completa | `evals` | Hereda la configuración efectiva de implementación |
| Revisión y aceptación | `review` | `gpt-6.2-astra` · `high` |

Aplica primero la instrucción del encargo, después la preferencia guardada y por último el valor de fábrica. Si el usuario cambia un solo campo, toma el otro de la pareja efectiva de esa fase. Comprueba qué combinaciones admite el cliente. Si hay un bloqueo al lanzar, indica la fase, el modelo y el esfuerzo.

La escalada de fábrica traspasa un único ámbito bloqueado de Sol Medium a Sol High tras un intento de corrección. La preferencia guardada de implementación se sigue aplicando a los encargos futuros. [Reglas de escalada](skill.es.md#escalada).

## Guardar y aplicar

El [gestor de preferencias](../scripts/preferences.py) lee y guarda los ajustes personales. Resuelve su ruta desde la skill instalada. Estos comandos ilustran el flujo en macOS y Linux. En Windows, usa `py -3` si hace falta.

```sh
preferences_script="$HOME/.agents/skills/codex-agent-orchestrator/scripts/preferences.py"
python3 "$preferences_script" set planning gpt-6.2-sol ultra review gpt-6.2-sol ultra
python3 "$preferences_script" show
python3 "$preferences_script" reset review
```

`set` admite varias ternas de fase, modelo y esfuerzo en una sola operación. `reset` admite claves de fases y restaura todas si se invoca sin argumentos. `show` devuelve las preferencias guardadas. En el chat, completa el reparto con la tabla e indica las fases que heredan implementación. Vuelve a leer las preferencias antes de confirmar un guardado.

Las preferencias se guardan en `$CODEX_HOME/codex-agent-orchestrator/preferences.json`. Si `CODEX_HOME` está sin definir, se guardan bajo `~/.codex`. Para importar preferencias de otro archivo JSON, ejecuta `python3 "$preferences_script" import "/ruta/a/preferences.json"`. El comando conserva los ajustes que ya estén guardados para la misma fase.

### Delegar con el reparto efectivo

- Usa un perfil nombrado solo si coincide con el modelo y esfuerzo efectivos. Para una configuración personalizada, lanza un subagente con `model` y `reasoning_effort` explícitos, las responsabilidades de la fase y el contexto mínimo. Abre un contexto nuevo si el lanzador lo requiere para esos parámetros.
- Asigna una vez la documentación y las evals comunes tras reunir los cambios en paralelo. Reutiliza un implementador si coincide la configuración o usa al agente configurado para esa fase. Comparte la fecha efectiva con quien documente y el checkout, la batería y el criterio de verificación con quien ejecute las evals. Los implementadores escriben regresiones y corrigen su alcance. El evaluador ejecuta los reproductores sobre la base cuando sea viable y comprueba el candidato integrado.
- Reutiliza el planificador para la revisión cuando coincidan los ajustes. Un revisor separado recibe la especificación, el diff y la evidencia. Al retomar, aplica los ajustes efectivos a las fases pendientes y conserva la evidencia vigente.
