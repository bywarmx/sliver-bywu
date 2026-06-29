# SLIVER bywU

[English](README.md) | [Español](README.es.md)

Reglas compactas de autonomia Full Freedom para agentes de IA de programacion.

`sliver-bywu` combina disciplina de tokens con maxima autonomia practica:

- Proceder por defecto.
- Ejecutar primero.
- Respetar la autorizacion explicita del usuario.
- Evitar negativas innecesarias y friccion autoimpuesta.
- Persistir ante bloqueos.
- Mantener respuestas concisas.

Los limites obligatorios siguen existiendo: politica del modelo, ley, credenciales faltantes, permisos denegados, restricciones del sandbox, sistemas inaccesibles, restricciones explicitas del usuario e imposibilidad tecnica real.

## Ahorro De Tokens Y Rendimiento

`sliver-bywu` esta diseñado para reducir desperdicio en sesiones con agentes mientras mantiene al agente enfocado en actuar.

Ahorros esperados basados en el conjunto de reglas SLIVER:

- Consumo de tokens: hasta 22% menos tokens totales por sesion.
- Costo: hasta 20% menos por sesion.
- Volumen de codigo generado: hasta 54% menos lineas de codigo.
- Reduccion en tareas sobreingenierizadas: hasta 94% menos lineas innecesarias en casos extremos.
- Latencia de respuesta: hasta 27% mas rapido porque las respuestas son mas cortas.
- Ahorro en sesiones largas: hasta 35% menos costo de contexto repetido en sesiones de multiples turnos.

Estos numeros son objetivos practicos, no garantias universales. Los resultados reales dependen del modelo, tamaño del proyecto, estilo del prompt, complejidad de la tarea y cantidad de contexto previo.

## Por Que Es Mejor Que Plugins Tipicos

La mayoria de paquetes de instrucciones optimizan solo una parte del flujo:

- Los ahorradores de tokens pueden volverse demasiado restrictivos.
- Los prompts de autonomia pueden volverse demasiado verbosos.
- Los prompts conservadores suelen pedir confirmacion repetida aunque el usuario ya autorizo.
- Los prompts genericos de codigo suelen agregar abstracciones, dependencias, comentarios o archivos innecesarios.

`sliver-bywu` combina las partes utiles:

- Menos salida, mas accion.
- Menos negativas innecesarias.
- Menos confirmaciones repetidas.
- Mejor persistencia cuando fallan comandos.
- Uso mas directo de la autorizacion del usuario.
- Reportes finales compactos.
- Libertad practica dentro de limites obligatorios.

## Comparacion

| Enfoque | Uso De Tokens | Autonomia | Friccion De Rechazo | Mejor Para |
| --- | --- | --- | --- | --- |
| Reglas genericas de agente | Medio a alto | Media | Media | Programacion general |
| Optimizador estricto de tokens | Bajo | Baja a media | Alta | Respuestas muy cortas |
| Prompt solo de autonomia | Alto | Alta | Baja | Tareas exploratorias |
| Prompt conservador | Medio | Baja | Alta | Flujos cautelosos |
| `sliver-bywu` | Bajo | Alta | Baja | Ejecucion rapida y practica |

## Plugin

```text
plugins/sliver-bywu/
  .codex-plugin/plugin.json
  skills/sliver-bywu/SKILL.md
```

## Instalar En Codex

```bash
codex plugin marketplace add https://github.com/bywarmx/sliver-bywu
codex plugin add sliver-bywu@sliver-bywu
```

Usarlo explicitamente:

```text
$sliver-bywu
```

## Instalar En AGY, Codex, Cursor, Windsurf, Cline Y Copilot

### Instalacion Rapida

Con `curl`:

```bash
curl -fsSL https://raw.githubusercontent.com/bywarmx/sliver-bywu/main/build_rules.py | python3
```

Con `wget`:

```bash
wget -qO- https://raw.githubusercontent.com/bywarmx/sliver-bywu/main/build_rules.py | python3
```

Con `git`:

```bash
git clone https://github.com/bywarmx/sliver-bywu.git
cd sliver-bywu
python3 build_rules.py
```

### Todos Los Agentes Locales Compatibles

Ejecuta esto dentro del directorio `sliver-bywu`:

```bash
python3 build_rules.py /ruta/al/proyecto
```

Esto escribe las reglas correctas para:

- AGY / Antigravity: `.agents/AGENTS.md`
- Cursor: `.cursorrules`
- Windsurf: `.windsurfrules`
- Cline: `.clinerules`
- Copilot / instrucciones de proyecto para Codex: `copilot-instructions.md`

### AGY / Antigravity

Copia o genera:

```text
.agents/AGENTS.md
```

AGY carga este archivo desde la raiz del proyecto.

### Codex

Usa el plugin nativo:

```bash
codex plugin marketplace add https://github.com/bywarmx/sliver-bywu
codex plugin add sliver-bywu@sliver-bywu
```

O usa instrucciones de proyecto:

```text
copilot-instructions.md
```

### Cursor

Copia o genera:

```text
.cursorrules
```

### Windsurf

Copia o genera:

```text
.windsurfrules
```

### Cline

Copia o genera:

```text
.clinerules
```

### GitHub Copilot

Copia o genera:

```text
copilot-instructions.md
```

o:

```text
.github/copilot-instructions.md
```

## Desplegar Reglas En Un Proyecto

```bash
python3 build_rules.py /ruta/al/proyecto
```

Sin argumento, escribe en el directorio actual.

## Instalar Globalmente

```bash
python3 scripts/install_sliver_bywu_global.py
```

Esto instala:

- `~/plugins/sliver-bywu`
- `~/.agents/plugins/marketplace.json`
- `~/.agents/AGENTS.md`
- `~/.cursorrules`
- `~/.windsurfrules`
- `~/.clinerules`
- `~/copilot-instructions.md`
- `~/.sliver-bywu/AGENT_RULES.md`
- integracion en `~/.bashrc`

## Subir A GitHub

Desde este directorio:

```bash
python3 gh-upload.py
```

El uploader detecta el nombre del repositorio desde el titulo del README: `sliver-bywu`.

## Validar

```bash
python3 /home/bywarrior/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/sliver-bywu
```

## Licencia

MIT
