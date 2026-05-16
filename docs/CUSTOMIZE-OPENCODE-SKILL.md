# Skill: customize-opencode

## Descripcion General

Skill integrado de OpenCode para personalizar y configurar la herramienta. Este es un **built-in skill** meaning que esta embebido directamente en el codigo fuente de OpenCode, no existe como archivo fisico en disco.

**Ubicacion en codigo fuente:** `packages/opencode/src/skill/index.ts`

---

## Funcionamiento

### Carga de Configuracion

opencode valida su configuracion de manera estricta y **se niega a iniciar** cuando un campo es incorrecto. Los schemas documentados aqui son un resumen, NO la fuente de verdad.

### Fuente de Verdad

El listado autorizado de cada opcion de configuracion - con tipos de campo, enums, defaults y descripciones - vive en el JSON Schema publicado:

```
https://opencode.ai/config.json
```

Si un campo no esta documentado aqui, o necesitas confirmar una forma exacta antes de escribir config, **obtener esa URL y leer el schema directamente** en lugar de adivinar. opencode falla duramente en config invalida, entonces el costo de una forma incorrecta es un inicio roto.

Cada `opencode.json` debe declarar `"$schema": "https://opencode.ai/config.json"` para que el editor del usuario detecte errores mientras escribe.

---

## Aplicando Cambios

Config se carga una vez cuando opencode inicia y **no se recarga en caliente**. Despues de guardar cambios a `opencode.json`, un archivo de agente, un skill, un plugin, o cualquier otro archivo de configuracion, **decirle al usuario que salga y reinicie opencode** para que los cambios tomen efecto. La sesion en ejecucion seguira usando la config ya cargada hasta entonces.

---

## Donde Viven los Archivos

| Scope | Path |
|-------|------|
| Project config | `./opencode.json`, `./opencode.jsonc`, or `.opencode/opencode.json` (opencode camina hacia arriba desde cwd hasta la raiz del worktree) |
| Global config | `~/.config/opencode/opencode.json` (NO `~/.opencode/`) |
| Project agents | `.opencode/agent/<name>.md` or `.opencode/agents/<name>.md` |
| Global agents | `~/.config/opencode/agent(s)/<name>.md` |
| Project skills | `.opencode/skill(s)/<name>/SKILL.md` |
| Global skills | `~/.config/opencode/skill(s)/<name>/SKILL.md` |
| External skills (auto-loaded) | `~/.claude/skills/<name>/SKILL.md`, `~/.agents/skills/<name>/SKILL.md` |

Configs de cada scope se mezclan con deep-merge. ProjectOverride global. Claves de nivel superior desconocidas en `opencode.json` son rechazadas con `ConfigInvalidError`.

---

## opencode.json

Todos los campos son opcionales.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "username": "string",
  "model": "provider/model-id",
  "small_model": "provider/model-id",
  "default_agent": "agent-name",
  "shell": "/bin/zsh",
  "logLevel": "DEBUG" | "INFO" | "WARN" | "ERROR",
  "share": "manual" | "auto" | "disabled",
  "autoupdate": true | false | "notify",
  "snapshot": true,
  "instructions": ["AGENTS.md", "docs/style.md"],

  "skills": {
    "paths": [".opencode/skills", "/abs/path/to/skills"],
    "urls": ["https://example.com/.well-known/skills/"]
  },

  "agent": {
    "my-agent": {
      "model": "anthropic/claude-sonnet-4-6",
      "mode": "subagent",
      "description": "...",
      "permission": { "edit": "deny" }
    }
  },

  "command": {
    "deploy": { "description": "...", "prompt": "..." }
  },

  "provider": {
    "anthropic": { "options": { "apiKey": "..." } }
  },
  "disabled_providers": ["openai"],
  "enabled_providers": ["anthropic"],

  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp"],
      "enabled": true,
      "env": {}
    },
    "remote-thing": {
      "type": "remote",
      "url": "https://...",
      "headers": { "Authorization": "Bearer ..." }
    }
  },

  "plugin": [
    "opencode-gemini-auth",
    "opencode-foo@1.2.3",
    "./local-plugin.ts",
    ["opencode-bar", { "option": "value" }]
  ],

  "permission": {
    "edit": "deny",
    "bash": { "git *": "allow", "*": "ask" }
  },

  "formatter": false,
  "lsp": false,

  "experimental": {
    "primary_tools": ["edit"],
    "mcp_timeout": 30000
  },

  "tool_output": { "max_lines": 200, "max_bytes": 8192 },

  "compaction": { "auto": true, "tail_turns": 15 }
}
```

### Notas de Shape

- `model` siempre lleva prefijo de provider: `"anthropic/claude-sonnet-4-6"`.
- `skills` es un objeto con `paths` y/o `urls`, no un array.
- `agent` es un objeto con keys por nombre de agente, no un array.
- `plugin` es un array de strings o tuplas `[name, options]`, no un objeto.
- `mcp[name].command` es un array de strings, nunca un string simple. `type` es requerido.
- `permission` es o una accion string o un objeto con keys por nombre de tool.

---

## Skills

opencode's skill loader escanea por `**/SKILL.md` dentro de directorios de skill. El archivo se nombra `SKILL.md` exactamente, y vive en su propia carpeta nombrada segun el skill:

```
.opencode/skills/my-skill/SKILL.md
```

### Frontmatter

```markdown
---
name: my-skill
description: One sentence covering what this skill does AND when to trigger it. Front-load the literal keywords or filenames the user is likely to say.
---

# My Skill

(skill body in markdown: instructions, examples, references)
```

- `name` es requerido, lowercase hyphen-separated, hasta 64 chars, y hace match con el nombre de la carpeta.
- `description` es efectivamente requerido: skills sin uno son filtrados y nunca mostrados al modelo. Cubren tanto **que** hace el skill como **cuando** usarlo. Escribir en tercera persona ("Use when...", no "I help with..."). Poner primero keywords concretos y filenames; cerrar con "Use ONLY when..." si el skill debe mantenerse callado en temas adyacentes.
- Opcional: `license`, `compatibility`, `metadata` (string-string map).

Registrar skills desde ubicaciones no-default via `skills.paths` (escaneados recursivamente por `**/SKILL.md`) y `skills.urls` (cada URL sirve una lista de skills).

---

## Agents

Dos formas de definir un agente. Usar la forma de archivo para cualquier cosa no-trivial.

### Inline (en `opencode.json`)

```json
{
  "agent": {
    "my-reviewer": {
      "description": "Reviews PRs for style violations.",
      "mode": "subagent",
      "model": "anthropic/claude-sonnet-4-6",
      "permission": { "edit": "deny", "bash": "ask" },
      "prompt": "You are a strict PR reviewer..."
    }
  }
}
```

### Archivo

```
.opencode/agent/my-reviewer.md      OR     .opencode/agents/my-reviewer.md
```

```markdown
---
description: Reviews PRs for style violations.
mode: subagent
model: anthropic/claude-sonnet-4-6
permission:
  edit: deny
  bash: ask
---

You are a strict PR reviewer. Focus on...
```

El body del archivo se convierte en el `prompt` del agente. No poner `prompt:` en el frontmatter.

`mode` es uno de `"primary"`, `"subagent"`, `"all"`.

Frontmatter fields de nivel superior permitidos: `name, model, variant, description, mode, hidden, color, steps, options, permission, disable, temperature, top_p`. Cualquier campo desconocido es silenciosamente enviado a `options`.

Para deshabilitar un agente built-in: `agent: { build: { disable: true } }`, o en un archivo, `disable: true` en frontmatter.

`default_agent` debe apuntar a un agente no-hidden, modo primary.

### Agentes Built-in

opencode incluye `build`, `plan`, `general`, `explore`, mas opcionalmente `scout` (limitado a `OPENCODE_EXPERIMENTAL_SCOUT`). Agentes internos ocultos: `compaction`, `title`, `summary`. Para sobreescribir campos de un built-in: definir la misma key en `agent: { <name>: { ... } }`.

---

## Plugins

`plugin:` es un array. Cada entrada es una de:

```json
"plugin": [
  "opencode-gemini-auth",            // npm spec, latest
  "opencode-foo@1.2.3",              // npm spec, pinned
  "./local-plugin.ts",               // file path, relative to the declaring config
  "file:///abs/path/plugin.js",      // file URL
  ["opencode-bar", { "key": "val" }] // tuple form with options
]
```

Auto-descubiertos plugins (sin entrada de config needed): cualquier archivo `*.ts` o `*.js` en `.opencode/plugin/` o `.opencode/plugins/`.

Un plugin module exporta `default` (o cualquier export nominado) de tipo `Plugin = (input: PluginInput, options?) => Promise<Hooks>`. El export es una funcion, no un objeto literal, y la funcion retorna un objeto (retornar `{}` si no hay nada que registrar).

```ts
import type { Plugin } from "@opencode-ai/plugin"

export default (async ({ client, project, directory, $ }) => {
  return {
    config: (cfg) => {
      // cfg is the live merged config; mutate fields here.
    },
    "tool.execute.before": async (input, output) => {
      // mutate output.args before the tool runs
    },
  }
}) satisfies Plugin
```

### Hooks Disponibles

Mutate `output` in place; return `void`:

- `event(input)`: every bus event
- `config(cfg)`: once on init with the merged config
- `chat.message`, `chat.params`, `chat.headers`
- `tool.execute.before`, `tool.execute.after`
- `tool.definition`
- `command.execute.before`
- `shell.env`
- `permission.ask`
- `experimental.chat.messages.transform`, `experimental.chat.system.transform`,
  `experimental.session.compacting`, `experimental.compaction.autocontinue`,
  `experimental.text.complete`

Especiales (no callbacks): `tool: { my_tool: { ... } }`, `auth: { ... }`, `provider: { ... }`.

---

## MCP Servers

`mcp:` es un objeto con keys por nombre de server. Cada server es discriminado por `type`:

```json
{
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp"],
      "enabled": true,
      "env": { "BROWSER": "chromium" }
    },
    "github": {
      "type": "remote",
      "url": "https://...",
      "enabled": true,
      "headers": { "Authorization": "Bearer ${GITHUB_TOKEN}" }
    },
    "old-server": { "enabled": false }
  }
}
```

`command` es un array de strings. `type` es requerido. Usar `enabled: false` para deshabilitar un server heredado de un config padre.

---

## Permissions

```json
"permission": {
  "edit": "deny",
  "bash": { "git *": "allow", "rm *": "deny", "*": "ask" },
  "external_directory": { "~/secrets/**": "deny", "*": "allow" }
}
```

Acciones: `"allow"`, `"ask"`, `"deny"`.

Formas por-tool: `"allow"` shorthand (tratado como `{"*": "allow"}`), o un objeto `{ pattern: action }`. Dentro de un objeto, **el orden de insercion importa**. opencode evalua la ULTIMA regla que hace match, entonces poner reglas broad primero y narrow al final.

`permission: "allow"` (un string al nivel superior) es shorthand para "allow everything" y rara vez es lo que el usuario quiere.

Keys de permission conocidas: `read, edit, glob, grep, list, bash, task, external_directory, todowrite, question, webfetch, websearch, repo_clone, repo_overview, lsp, doom_loop, skill`. Algunas de estas (`todowrite, question, webfetch, websearch, doom_loop`) solo aceptan una accion flat, no un objeto por-pattern.

Patrones de `external_directory` son filesystem paths (usar `~/`, absolute paths, o globs como `~/projects/**`).

Per-agent `permission:` sobreescribe top-level `permission:`. Plan Mode vive en las reglas del agente `plan` (`edit: deny *`).

---

## Escape Hatches

Cuando el config del usuario esta roto y opencode no inicia, estos env vars ayudan:

- `OPENCODE_DISABLE_PROJECT_CONFIG=1`: skip project's local `opencode.json` y empezar desde globals nomas. Ejecutar desde el directorio del proyecto, opencode carga, el usuario edita el archivo roto, luego reinician sin el flag.
- `OPENCODE_CONFIG=/path/to/file.json`: cargar un config adicional explicito.
- `OPENCODE_CONFIG_CONTENT='{"$schema":"https://opencode.ai/config.json"}'`: inyectar inline JSON como un merge final de scope local.
- `OPENCODE_DISABLE_DEFAULT_PLUGINS=1`: skip default plugins.
- `OPENCODE_PURE=1`: skip external plugins enteramente.
- `OPENCODE_DISABLE_EXTERNAL_SKILLS=1`, `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1`: skip los scans de skill externos bajo `~/.claude/` y `~/.agents/`.

---

## Reglas al Proponer Edits

- Validar contra el schema antes de escribir. Si no estas seguro de la forma exacta de un campo, o el campo no esta cubierto en este skill, obtener `https://opencode.ai/config.json` y leer el schema directamente en lugar de adivinar.
- Preservar `$schema` y cualquier campo existente que el usuario no pidio cambiar.
- Para definiciones de agent, skill y plugin, preferir crear nuevos archivos en la ubicacion correcta sobre inline todo en `opencode.json`.
- Si el config existente del usuario esta malformado, apuntarlos a los env vars escape hatches para que puedan editar desde dentro de opencode sin romper su sesion.
- Despues de guardar cualquier cambio de config, recordar al usuario salir y reiniciar opencode - sesiones en ejecucion siguen usando la config ya cargada.

---

## Notas de Implementacion

- Para tareas que abarcan multiples dominios (codigo + research + devops) o necesitan > 3 sub-tareas, usar el skill `agent-orchestration` para descomponer en DAGs.
- Para investigacion continua, usar el skill `research-autonomous`.
- Para auditoria de seguridad, invocar `security-auditor` subagent.
- Para verificacion final, invocar `regression-validator` despues de completada la tarea.

---

## Errores Comunes y Soluciones

### Error: "Unexpected server error" en config.providers, app.agents, config.get

Este error indica que opencode no puede inicializar correctamente. Causas comunes:

1. **Provider no configurado**: El modelo especificado no tiene provider configurado con API key
2. **Paths de instrucciones incorrectos**: Los archivos referenciados en `instructions` no existen
3. **Skill paths invalidos**: Directorios referenciados no existen
4. **Demasiados archivos de instrucciones**: Mas de 60 archivos puede causar problemas de inicio

### Solucion Rapida

Usar env vars para cargar config limpio:

```bash
OPENCODE_DISABLE_PROJECT_CONFIG=1 OPENCODE_CONFIG_CONTENT='{"$schema":"https://opencode.ai/config.json","model":"anthropic/claude-sonnet-4-6","provider":{"anthropic":{"options":{"apiKey":"tu-key"}}}}' opencode
```

---

## Recursos Externos

- Schema completo: https://opencode.ai/config.json
- Documentacion oficial: https://opencode.ai/docs/
- Repositorio: Paquetes en `packages/opencode/src/skill/index.ts`