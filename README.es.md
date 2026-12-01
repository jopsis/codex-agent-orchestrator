# Codex Agent Orchestrator

[English](README.md)

**Versión 1.5**

Skill de Codex que reparte el trabajo según la complejidad, define las regresiones antes de implementar y revisa el resultado con evidencia. Permite guardar el modelo y el esfuerzo de cada fase y retomar tareas largas desde un único registro local.

## Instalación

Usa Codex con subagentes habilitados y Python 3.8 o posterior. El modelo y el esfuerzo de cada fase deben estar disponibles en tu cliente de Codex. [Subagentes en Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents).

### Instalar con Codex

```text
Instala Codex Agent Orchestrator 1.5 desde https://github.com/jopsis/codex-agent-orchestrator/releases/tag/v1.5. Descarga y descomprime el ZIP adjunto, ejecuta python3 install.py en la carpeta extraída y verifica la instalación.
```

### Instalación manual

Descomprime el ZIP de la versión o clona la etiqueta. [Descargar el ZIP de la 1.5](https://github.com/jopsis/codex-agent-orchestrator/releases/download/v1.5/codex-agent-orchestrator-1.5.zip).

```sh
git clone --branch v1.5 https://github.com/jopsis/codex-agent-orchestrator.git
cd codex-agent-orchestrator
```

Desde la carpeta extraída o clonada, ejecuta:

```sh
python3 install.py
```

En Windows, ejecuta `py -3 install.py`. El instalador copia la skill en `~/.agents/skills/codex-agent-orchestrator/` y añade los perfiles opcionales que falten en `$CODEX_HOME/agents/` o `~/.codex/agents/`. Abre un chat nuevo de Codex. Si la skill no aparece, reinicia el cliente. [Detección de skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Uso

Selecciona **GPT-6.2 Astra** con razonamiento **High** para el chat principal en Codex. Este comando abre un chat con esos ajustes en la CLI.

```sh
codex -m gpt-6.2-astra -c 'model_reasoning_effort="high"'
```

Copia el prompt y sustituye el marcador por tu tarea. Aplica el reparto por defecto de la skill instalada solo para esta tarea y conserva tus preferencias guardadas.

```text
$codex-agent-orchestrator Planifica, implementa y valida esta tarea con el reparto por defecto.

[Describe la tarea]
```

> $codex-agent-orchestrator Guarda Sol 6.2 Ultra para planificación y revisión.

> $codex-agent-orchestrator Retoma la tarea desde [ruta del registro].

Astra High planifica, coordina y decide la aceptación. Sol Medium implementa, documenta y ejecuta las evals. El coordinador lanza agentes directos Sol Medium en paralelo cuando sus alcances de escritura son independientes. Si el mismo bloqueo de implementación se puede reproducir tras un intento de corrección, Sol High asume ese ámbito. El coordinador reúne los resultados y ejecuta las evals comunes sobre el candidato integrado antes de la revisión. El trabajo pequeño o con dependencias se ejecuta en orden.

[Diagrama del flujo](skills/codex-agent-orchestrator/references/workflow.es.md) · [Preferencias de modelo](skills/codex-agent-orchestrator/references/preferences.es.md) · [Plantilla del registro](skills/codex-agent-orchestrator/references/task-record.es.md).

## Actualización con las preferencias guardadas

### Actualizar con Codex

```text
Actualiza Codex Agent Orchestrator a la 1.5 desde https://github.com/jopsis/codex-agent-orchestrator/releases/tag/v1.5. Ejecuta el instalador del ZIP y verifica que se conservan mis preferencias, perfiles personalizados y registros de tareas.
```

### Actualización manual

Para una instalación desde ZIP, extrae el ZIP de la versión nueva y ejecuta `install.py` desde ahí. Si instalaste desde Git, descarga las etiquetas, cambia a la versión que quieras y ejecuta el mismo instalador. Este ejemplo selecciona la 1.5.

```sh
git fetch origin --tags
git switch --detach v1.5
python3 install.py
```

El instalador sustituye la carpeta de la skill, actualiza los perfiles de fábrica intactos de versiones anteriores y conserva los perfiles personalizados. Guarda una copia de cualquier edición que hayas hecho dentro de esa carpeta antes de actualizar. Las preferencias personales tienen prioridad sobre los valores de la versión. Para restaurar el reparto por defecto en tareas futuras, pide a la skill que restablezca las preferencias de las fases correspondientes. Los registros quedan en tu espacio de trabajo. [Rutas y comandos de preferencias](skills/codex-agent-orchestrator/references/preferences.es.md).

[Licencia MIT](LICENSE).
