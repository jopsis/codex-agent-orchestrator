# Codex Agent Orchestrator

[English](../SKILL.md) · [Diagrama del flujo](workflow.es.md)

El chat principal usa GPT-6.2 Astra High por defecto para planificar, coordinar y decidir la aceptación. El usuario elige el modelo y el esfuerzo del chat principal en Codex. Si está activa otra configuración, indica cuál coordina cuando puedas verificarla. Delega la planificación o la revisión si su pareja efectiva difiere de la del chat. Reutiliza el agente delegado en ambas fases si coinciden los ajustes. Respeta el reparto y las evals que pida el usuario.

Al empezar o retomar un encargo, comprueba una vez las [preferencias personales](preferences.es.md). Si existe el archivo de preferencias, léelo con `scripts/preferences.py show`. Resuelve cada fase en este orden: instrucción del encargo, preferencia guardada y valor de fábrica. Guarda preferencias únicamente si el usuario lo pide. Usa la misma guía para consultar o restablecer el reparto.

En tareas largas que puedan continuar en otro chat, mantén un [registro único](task-record.es.md). Guarda cada fase completada y cualquier bloqueo. Para retomar, abre primero el registro, comprueba el checkout y la evidencia aplicable, y sigue por el paso pendiente. Al traspasar o entregar, incluye la ruta del registro.

## Recepción y triaje

Identifica el entregable, las fuentes, el alcance y la evidencia de cierre. Reutiliza el contexto disponible. Pide información cuando pueda cambiar el resultado y no sea posible verificarla.

| Encargo | Modelo de fábrica | Perfil opcional |
|---|---|---|
| Localizar referencias, extraer hechos o clasificar con reglas dadas | GPT-6 Luna High | `orchestrator_reader` |
| Edición acotada, documentación o comprobaciones conocidas | GPT-6.2 Sol Medium | `orchestrator_routine` |
| Planificación, coordinación y aceptación | GPT-6.2 Astra High | `orchestrator_planner_reviewer` al delegar planificación o revisión |
| Implementación, correcciones acotadas, documentación y evals | GPT-6.2 Sol Medium | `orchestrator_implementer` |
| Bloqueo de implementación persistente | GPT-6.2 Sol High | `orchestrator_escalation` |

Elige la ruta más corta que cubra el encargo. Mantén el trabajo pequeño o acoplado con un solo agente, o usa el chat principal si coinciden el modelo y el esfuerzo. Vuelve a planificación si aparece una decisión de diseño que cambia el resultado o el alcance. Cuando haya partes independientes que justifiquen el paralelismo, [delégalas juntas](workflow.es.md#trabajo-en-paralelo).

Pasa a cada agente el objetivo, el alcance, el checkout y las referencias pertinentes. Traslada decisiones, resultados y rutas a la evidencia. Espera a los agentes mediante notificaciones o esperas por evento. Si vence una espera sin novedades, vuelve a esperar. Repite comprobaciones desde la coordinación solo cuando haga falta independencia, falte evidencia decisiva o haya resultados contradictorios.

## Paralelismo de un solo nivel

Solo el chat principal abre agentes. Incluye ese límite en cada encargo y pide a cada agente que entregue evidencia desde su propio hilo. Lanza los agentes de las partes independientes antes de esperar resultados. Asigna a cada uno un entregable y un alcance de escritura exclusivo. Ejecuta en orden los trabajos que comparten archivos de escritura o dependen de otro resultado. Respeta las plazas disponibles y usa el número mínimo de agentes que compense.

Recoge todos los resultados necesarios, resuelve los solapes y reúne un único candidato. Ejecuta las evals comunes sobre ese candidato antes de enviar el diff y la evidencia al revisor. Si falta un resultado, hay un conflicto abierto o falla una eval requerida, deja ese punto pendiente o identifica el bloqueo.

## Escalada

Devuelve el bloqueo o hallazgo relevante al implementador responsable para que haga un intento de corrección al mismo esfuerzo. Si el mismo bloqueo de implementación persiste y el fallo se puede reproducir, el coordinador traspasa solo ese ámbito de Sol Medium a un agente directo Sol High. Detén las escrituras del responsable anterior antes del traspaso. Pasa el diff actual, la reproducción, el intento anterior y los criterios de aceptación. Mantén los demás encargos con sus responsables y repite las evals afectadas sobre el candidato integrado.

Resuelve desde la coordinación los permisos pendientes, los requisitos del entorno y las dependencias. Devuelve los cambios de contrato a planificación. Si Sol High sigue bloqueado o necesita una decisión externa, comunica el bloqueo concreto con su evidencia. Sigue la política de escalada que indique el usuario.

## Planificar, implementar y revisar

1. **Planificación.** Usa el chat principal si su configuración confirmada coincide o delega la planificación. Define las regresiones antes de modificar el runtime. Incluye el punto de entrada, el reproductor, el resultado observable, el comportamiento vecino que debe preservarse y los efectos laterales relevantes.
2. **Implementación y pruebas.** Entrega la especificación al implementador o divídela en encargos independientes. Escribe las regresiones, verifica que reproducen el defecto en la base cuando sea viable e implementa. Verifica que las evals importan o ejecutan el código del checkout previsto. Conserva las aserciones al ajustar fixtures para ejercer el mismo contrato. Tras integrar, asigna una vez la documentación y las evals comunes, reutilizando un agente si coinciden los ajustes de la fase. Registra comandos, resultados de base y candidato, archivos afectados y pendientes. Genera los derivados desde las fuentes finales.
3. **Revisión y entrega.** Reutiliza el planificador si coincide la configuración de revisión. El revisor contrasta el diff integrado, los casos negativos y vecinos y las evals con la especificación y emite un veredicto explícito. Envía los hallazgos al responsable de cada alcance afectado. Repite las evals afectadas sobre el candidato integrado actualizado. Si cambia el contrato, vuelve al planificador. Entrega el resultado aceptado o el bloqueo concreto.

Usa un perfil nombrado si su modelo y esfuerzo coinciden con la pareja efectiva. Para otra pareja, usa un subagente con modelo y esfuerzo explícitos. Verifica la configuración efectiva y comunica cualquier bloqueo antes de sustituir un modelo.

## Documentación y traspaso

Pasa al responsable de documentación la fecha efectiva y su fuente. Usa la fecha del hito del proyecto o la fecha y zona horaria del usuario para entradas de hoy. Contrasta la nota, el changelog y los metadatos aplicables antes de regenerar los derivados. Conserva las fechas históricas y comunica la fecha y los archivos verificados.

Al entregar, informa del resultado, el veredicto, la evidencia y lo que quede pendiente. Publica en servicios externos dentro del alcance autorizado. Al medir consumo, incluye al coordinador y a todos los subagentes y distingue estimaciones y cargos.
