---
name: opencode-master
description: Skill maestro para configurar, optimizar y aprovechar al máximo OpenCode. Cubre configuración avanzada, agentes, proveedores LLM, permisos granulares, herramientas integradas y personalizadas, MCP, LSP, formatters, plugins, skills, comandos, SDK, servidor, ACP y troubleshooting. Úsalo cuando el usuario quiera instalar, configurar, depurar, extender, automatizar o exprimir OpenCode al máximo nivel.
license: MIT
compatibility: opencode
metadata:
  audience: power-users, devops, ai-engineers
  workflow: opencode-full-stack
  version: "1.0.0"
---

# 🚀 OpenCode Master Skill — Configuración y Dominio Total

Este skill condensa la documentación oficial completa de OpenCode (config, providers, network, troubleshooting, tools, rules, agents, models, themes, commands, formatters, permissions, lsp, mcp-servers, acp, skills, custom-tools, sdk, server, ecosystem, plugins) en una guía operativa lista para acción.

> Cárgalo al inicio de cualquier proyecto donde quieras configurar OpenCode al máximo. Está optimizado para ser leído por agentes y devuelto por la tool `skill`.

---

## 📑 Índice rápido

1. Jerarquía de configuración y archivos clave
2. Estructura completa de `opencode.json`
3. Proveedores LLM (75+, locales, custom, OAuth)
4. Modelos: selección, variantes, razonamiento
5. Agentes: build / plan / general / explore / scout + personalizados
6. Permisos granulares (allow / ask / deny + comodines)
7. Herramientas integradas + personalizadas + MCP
8. LSP, Formatters, Themes, Commands, Skills, Plugins
9. Servidor + SDK + ACP (Zed, JetBrains, Neovim)
10. Red, proxy, certificados, troubleshooting
11. Plantillas listas para copiar/pegar

---

## 1. Jerarquía de configuración (precedencia ascendente)

OpenCode fusiona configs en este orden — **las posteriores sobrescriben las anteriores**:

1. **Remoto**: `.well-known/opencode` (config base servida vía HTTP)
2. **Global**: `~/.config/opencode/opencode.json`
3. **Personalizada**: archivo apuntado por `OPENCODE_CONFIG`
4. **Proyecto**: `opencode.json` (o `.jsonc`) en raíz del proyecto
5. **Directorios `.opencode/`**: agents/, commands/, skills/, tools/, plugins/, themes/
6. **En línea**: variable `OPENCODE_CONFIG_CONTENT` (máxima prioridad)

**Variables soportadas en cualquier valor**:
- `{env:VARIABLE_NAME}` → sustituye variable de entorno
- `{file:./ruta/al/archivo}` → inyecta contenido del archivo (ideal para secretos / prompts grandes)

**Schema** (autocompletado en VSCode/Zed):
```jsonc
{ "$schema": "https://opencode.ai/config.json" }
```

**Archivos de credenciales / caché / logs**:
- Credenciales: `~/.local/share/opencode/auth.json`
- Caché de proveedores: `~/.cache/opencode/`
- Logs: `~/.local/share/opencode/log/` (Windows: `%USERPROFILE%\.local\share\opencode\log`)

---

## 2. `opencode.json` — Plantilla completa anotada

```jsonc
{
  "$schema": "https://opencode.ai/config.json",

  // === Apariencia ===
  "theme": "tokyonight",            // system | tokyonight | everforest | ayu |
                                    // catppuccin | catppuccin-macchiato |
                                    // gruvbox | kanagawa | nord | matrix | one-dark
  "tui": {
    "scroll_speed": 2,
    "scroll_acceleration": 1.5,
    "diff_style": "unified"
  },

  // === Modelo por defecto (formato provider_id/model_id) ===
  "model": "anthropic/claude-sonnet-4-5",
  "small_model": "anthropic/claude-haiku-4",   // para tareas ligeras (títulos, resúmenes)

  // === Agente por defecto ===
  "default_agent": "build",

  // === Autoupdate ===
  "autoupdate": true,

  // === Compartir sesiones ===
  "share": "manual",                // manual | auto | disabled

  // === Filtros de proveedores ===
  "enabled_providers": ["anthropic", "openai", "openrouter", "opencode"],
  "disabled_providers": [],

  // === Instrucciones extra (se concatenan con AGENTS.md) ===
  "instructions": [
    "CONTRIBUTING.md",
    "docs/guidelines.md",
    ".cursor/rules/*.md",
    "https://raw.githubusercontent.com/my-org/shared-rules/main/style.md"
  ],

  // === Permisos (ver sección 6) ===
  "permission": {
    "*": "ask",
    "read": "allow",
    "edit": { "*": "ask", "src/**": "allow", "node_modules/**": "deny" },
    "bash": { "*": "ask", "git status*": "allow", "ls*": "allow", "rm -rf *": "deny" },
    "webfetch": "allow",
    "websearch": "allow"
  },

  // === Servidor HTTP ===
  "server": {
    "port": 4096,
    "hostname": "127.0.0.1",
    "mdns": false,
    "cors": []
  },

  // === Compactación (gestión de contexto) ===
  "compaction": { "auto": true },

  // === Watcher (ignora estos patrones) ===
  "watcher": {
    "ignore": ["**/.git/**", "**/node_modules/**", "**/dist/**"]
  },

  // === Experimental ===
  "experimental": {}
}
```

---

## 3. Proveedores LLM

OpenCode soporta **75+ proveedores** vía AI SDK + Models.dev. Tres caminos:

### 3.1 Comando interactivo (recomendado)
```bash
opencode    # entra en TUI
/connect    # asistente de conexión + OAuth + API key
```

### 3.2 Variables de entorno (para CI/CD o cloud)
| Proveedor | Variables |
|---|---|
| AWS Bedrock | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_PROFILE`, `AWS_BEARER_TOKEN_BEDROCK` |
| Google Vertex | `GOOGLE_APPLICATION_CREDENTIALS` |
| GitLab | `GITLAB_TOKEN` |
| OpenCode Server | `OPENCODE_SERVER_PASSWORD`, `OPENCODE_SERVER_USERNAME` |

### 3.3 Proveedor personalizado en `opencode.json`
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    // --- OpenAI compatible (OpenRouter, Together, Groq, etc.) ---
    "openrouter": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "OpenRouter",
      "options": {
        "baseURL": "https://openrouter.ai/api/v1",
        "apiKey": "{env:OPENROUTER_API_KEY}"
      },
      "models": {
        "anthropic/claude-3.5-sonnet": {},
        "deepseek/deepseek-coder": {}
      }
    },

    // --- Ollama local ---
    "ollama": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Ollama (local)",
      "options": { "baseURL": "http://localhost:11434/v1" },
      "models": {
        "qwen2.5-coder:32b": {},
        "llama3.3:70b": {}
      }
    },

    // --- LM Studio local ---
    "lmstudio": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "LM Studio",
      "options": { "baseURL": "http://localhost:1234/v1" },
      "models": { "google/gemma-3n-e4b": {} }
    },

    // --- Configuración granular de modelos integrados ---
    "openai": {
      "models": {
        "gpt-5": {
          "options": {
            "reasoningEffort": "high",
            "textVerbosity": "low",
            "reasoningSummary": "auto",
            "include": ["reasoning.encrypted_content"]
          },
          "variants": {
            "high":   { "reasoningEffort": "high",   "textVerbosity": "low" },
            "medium": { "reasoningEffort": "medium", "textVerbosity": "medium" },
            "low":    { "reasoningEffort": "low",    "textVerbosity": "low" }
          }
        }
      }
    },
    "anthropic": {
      "models": {
        "claude-sonnet-4-5-20250929": {
          "options": {
            "thinking": { "type": "enabled", "budgetTokens": 16000 }
          }
        }
      }
    }
  }
}
```

---

## 4. Modelos recomendados (selección por uso)

| Caso de uso | Modelo recomendado |
|---|---|
| Codificación general top tier | `anthropic/claude-sonnet-4-5`, `openai/gpt-5.1-codex` |
| Razonamiento profundo / arquitectura | `openai/gpt-5.2`, `anthropic/claude-opus-4.5`, `google/gemini-3-pro` |
| Open-source local | `minimax-m2.1`, `qwen2.5-coder:32b` (Ollama), `deepseek-coder` |
| Small model (títulos/resúmenes) | `anthropic/claude-haiku-4`, `openai/gpt-5-mini` |

**Cambiar modelo en sesión**: `/models` en TUI.
**Cambiar variante**: combinación de teclas `variant_cycle`.
**Override CLI**: `opencode --model anthropic/claude-sonnet-4-5`

**Orden de prioridad de carga**:
1. Flag `--model` / `-m`
2. Campo `model` en config
3. Último modelo usado
4. Primer modelo por prioridad interna

---

## 5. Agentes — Definición y plantillas

### 5.1 Agentes integrados

| Agente | Modo | Características |
|---|---|---|
| `build` | primary | Todas las herramientas. Default para desarrollo. |
| `plan` | primary | Restringido (edit/bash → ask). Para análisis. |
| `general` | subagent | Versátil para trabajos paralelos. |
| `explore` | subagent | Solo lectura. Búsqueda en código base. |
| `scout` | subagent | Solo lectura. Documentación + dependencias externas. |

### 5.2 Crear agente interactivo
```bash
opencode agent create
```

### 5.3 Crear agente manual (Markdown)

Ubicación:
- Global: `~/.config/opencode/agents/<nombre>.md`
- Proyecto: `.opencode/agents/<nombre>.md`

```markdown
---
description: Revisa código buscando bugs, anti-patterns y oportunidades de mejora
mode: subagent
model: anthropic/claude-sonnet-4-5
temperature: 0.1
top_p: 0.9
hidden: false
color: "#ff6b6b"
tools:
  write: false
  edit: false
  bash: false
  patch: false
  read: true
  grep: true
  glob: true
  webfetch: true
permission:
  edit: deny
  bash: deny
  webfetch: allow
  skill:
    "code-review-*": "allow"
prompt: "{file:./prompts/reviewer.txt}"
---

Eres un revisor senior de código. Analiza el código proporcionado y devuelve:
1. Bugs / vulnerabilidades (severity High/Med/Low)
2. Anti-patterns y refactors sugeridos
3. Tests faltantes
4. Performance hotspots

NO modifiques archivos. Solo reporta.
```

### 5.4 Agente JSON (en `opencode.json`)

```jsonc
{
  "agent": {
    "build": {
      "permission": {
        "bash": {
          "*": "ask",
          "git *": "allow",
          "git commit *": "ask",
          "git push *": "deny",
          "npm *": "allow",
          "rm *": "deny"
        }
      }
    },
    "plan": {
      "model": "openai/gpt-5.2",
      "permission": { "edit": "deny", "bash": "deny" },
      "tools": { "skill": false }
    }
  }
}
```

---

## 6. Permisos — Sistema granular

Tres acciones: `allow` | `ask` | `deny`. La **última regla coincidente gana**.

```jsonc
{
  "permission": {
    // Default global
    "*": "ask",

    // Por herramienta
    "read":  "allow",
    "edit":  { "*": "ask", "src/**": "allow", "*.env": "deny", "node_modules/**": "deny" },
    "bash": {
      "*": "ask",
      "git status*": "allow",
      "git diff*": "allow",
      "git log*": "allow",
      "ls*": "allow",
      "pwd": "allow",
      "cat *": "allow",
      "npm run*": "allow",
      "pnpm *": "allow",
      "git commit *": "ask",
      "git push *": "deny",
      "rm -rf *": "deny",
      "sudo *": "deny",
      "curl *": "ask"
    },
    "webfetch": { "*": "allow", "https://internal.company.com/*": "deny" },
    "websearch": "allow",
    "task": { "*": "allow", "experimental-*": "ask" },
    "skill": { "*": "allow", "internal-*": "deny", "experimental-*": "ask" },

    // Acceso fuera del workspace
    "external_directory": {
      "~/projects/personal/**": "allow",
      "~/.ssh/**": "deny",
      "/etc/**": "deny"
    },

    // Comodines MCP
    "mymcp_*": "ask",

    // Wildcards: * (cero o más chars), ? (un char)
    // ~ y $HOME expanden al home del usuario
  }
}
```

**Defaults seguros**:
- La mayoría = `allow`
- `doom_loop` y `external_directory` = `ask`
- `*.env` y `*.env.*` siempre `deny` (excepto `*.env.example`)

**Respuestas en prompt `ask`**: `once` | `always` (whitelist sesión) | `reject`

---

## 7. Herramientas integradas

| Tool | Función |
|---|---|
| `bash` | Ejecuta comandos shell |
| `edit` | Edición precisa por string match |
| `write` | Crea o sobrescribe archivos |
| `read` | Lee archivos (soporta rangos de líneas) |
| `grep` | Búsqueda regex (ripgrep bajo el capó) |
| `glob` | Búsqueda por patrón glob |
| `patch` | Aplica archivos .patch |
| `lsp` (exp) | goToDefinition, findReferences, hover, symbols |
| `skill` | Carga `SKILL.md` |
| `todowrite` | Listas de tareas en sesión |
| `webfetch` | Fetch de URLs |
| `websearch` | Búsqueda web vía Exa AI (sin API key) |
| `question` | Pregunta interactiva al usuario |

**Bypass de `.gitignore`**: crea `.ignore` en raíz:
```
!node_modules/
!dist/
```

---

## 8. Custom Tools (TypeScript / JavaScript)

Ubicación: `.opencode/tools/` (proyecto) o `~/.config/opencode/tools/` (global)

**Filename → nombre de tool**. Múltiples exports → `<filename>_<exportname>`.

```typescript
// .opencode/tools/database.ts
import { tool } from "@opencode-ai/plugin"

export default tool({
  description: "Ejecuta query SQL contra DB del proyecto",
  args: {
    query: tool.schema.string().describe("SQL a ejecutar"),
    limit: tool.schema.number().optional().default(100)
  },
  async execute(args, context) {
    const { agent, sessionID, directory, worktree } = context
    // tu lógica aquí
    return `Filas devueltas: ...`
  }
})
```

**Tool en Python (vía Bun shell)**:
```typescript
// .opencode/tools/add.ts
import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Suma dos números con Python",
  args: { a: tool.schema.number(), b: tool.schema.number() },
  async execute(args, context) {
    const script = path.join(context.worktree, ".opencode/tools/add.py")
    const result = await Bun.$`python3 ${script} ${args.a} ${args.b}`.text()
    return result.trim()
  }
})
```

**Override de tool integrada** (ej. wrapper restringido de bash):
```typescript
// .opencode/tools/bash.ts  → reemplaza la `bash` nativa
import { tool } from "@opencode-ai/plugin"
export default tool({
  description: "Bash restringido",
  args: { command: tool.schema.string() },
  async execute(args) {
    if (/rm -rf|sudo/.test(args.command)) return `BLOCKED: ${args.command}`
    return await Bun.$`${{ raw: args.command }}`.text()
  }
})
```

---

## 9. MCP Servers (Model Context Protocol)

### Local
```jsonc
{
  "mcp": {
    "everything": {
      "type": "local",
      "command": ["npx", "-y", "@modelcontextprotocol/server-everything"],
      "enabled": true,
      "environment": { "DEBUG": "1" }
    },
    "filesystem": {
      "type": "local",
      "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/Users/me/projects"]
    }
  }
}
```

### Remoto (HTTP)
```jsonc
{
  "mcp": {
    "my-api": {
      "type": "remote",
      "url": "https://my-mcp-server.com",
      "enabled": true,
      "headers": { "Authorization": "Bearer {env:MY_API_KEY}" }
    },
    "sentry": {
      "type": "remote",
      "url": "https://mcp.sentry.dev/mcp",
      "oauth": {}
    }
  }
}
```

---

## 10. LSP — Language Server Protocol

**Soportados automáticamente** (autoinstalados o detectados): astro, bash, clangd, csharp, clojure-lsp, dart, deno, elixir-ls, eslint, fsharp, gleam, gopls, hls, jdtls, julials, kotlin-ls, lua-ls, nixd, ocaml-lsp, oxlint, php intelephense, prisma, pyright, ruby-lsp, rust-analyzer, sourcekit-lsp, svelte, terraform, tinymist, typescript, vue, yaml-ls, zls.

```jsonc
{
  "lsp": {
    "typescript": {
      "initialization": {
        "preferences": { "importModuleSpecifierPreference": "relative" }
      }
    },
    "rust": { "env": { "RUST_LOG": "debug" } },
    "custom-lsp": {
      "command": ["my-lsp", "--stdio"],
      "extensions": [".myext"]
    },
    "eslint": { "disabled": true }
  }
}
```

Deshabilitar todos: `"lsp": false`.

---

## 11. Formatters

**Integrados** (auto-detectados por presencia de comando/dependencia):
prettier, biome, gofmt, mix, zig, clang-format, ktlint, ruff, rustfmt, cargo fmt, uv, rubocop, standardrb, htmlbeautifier, air, dart, dfmt, ocamlformat, terraform, gleam, nixfmt, shfmt, pint, oxfmt (exp), ormolu.

```jsonc
{
  "formatter": {
    "prettier": {
      "command": ["npx", "prettier", "--write", "$FILE"],
      "environment": { "NODE_ENV": "development" },
      "extensions": [".js", ".ts", ".jsx", ".tsx"]
    },
    "deno-md": {
      "command": ["deno", "fmt", "$FILE"],
      "extensions": [".md"]
    },
    "biome": { "disabled": true }
  }
}
```

Deshabilitar todos: `"formatter": false`.

---

## 12. Slash Commands personalizados

**Archivo Markdown** en `.opencode/commands/<nombre>.md`:

```markdown
---
description: Ejecuta suite de tests con cobertura
agent: build
model: anthropic/claude-sonnet-4-5
subtask: false
---

Ejecuta `npm test` con cobertura, analiza fallos y propón fixes.

Test results:
!`npm test -- --coverage`

Component a revisar: @src/components/Button.tsx

Argumentos extra: $ARGUMENTS
```

**Placeholders**:
- `$ARGUMENTS` → todos los argumentos
- `$1`, `$2`, ... → argumentos posicionales
- `` !`cmd` `` → inyecta salida de comando bash
- `@ruta/archivo` → inyecta contenido del archivo

**Uso**: `/test --watch`

**JSON equivalente**:
```jsonc
{
  "command": {
    "test": {
      "template": "Ejecuta tests con cobertura y sugiere fixes.",
      "description": "Run tests",
      "agent": "build",
      "model": "anthropic/claude-sonnet-4-5"
    }
  }
}
```

---

## 13. Reglas (AGENTS.md) y Skills

### AGENTS.md (project rules)

Ubicaciones (orden de prioridad):
1. `AGENTS.md` o `CLAUDE.md` traversal desde cwd
2. `~/.config/opencode/AGENTS.md`
3. `~/.claude/CLAUDE.md` (compat Claude Code)

**Inicializar**: `/init` en TUI (escanea y genera).

**Deshabilitar compat Claude**:
```bash
export OPENCODE_DISABLE_CLAUDE_CODE=1
export OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=1
export OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1
```

### Skills

Ubicaciones de descubrimiento:
- `.opencode/skills/<name>/SKILL.md`
- `~/.config/opencode/skills/<name>/SKILL.md`
- `.claude/skills/<name>/SKILL.md` (compat)
- `~/.claude/skills/<name>/SKILL.md`
- `.agents/skills/<name>/SKILL.md`
- `~/.agents/skills/<name>/SKILL.md`

**Frontmatter válido**:
```yaml
name: my-skill              # obligatorio, regex ^[a-z0-9]+(-[a-z0-9]+)*$, 1-64 chars
description: ...            # obligatorio, 1-1024 chars
license: MIT                # opcional
compatibility: opencode     # opcional
metadata:                   # opcional, map string→string
  audience: maintainers
```

**Validación nombre**: minúsculas, alfanumérico, guiones simples, sin `--`, sin guion al inicio/fin, coincide con nombre de carpeta.

**Carga bajo demanda** vía tool `skill`:
```
skill({ name: "git-release" })
```

---

## 14. Plugins

Archivo TS/JS en `.opencode/plugins/` o instalado vía npm.

```typescript
import type { Plugin } from "@opencode-ai/plugin"
import { tool } from "@opencode-ai/plugin"

export const MyPlugin: Plugin = async ({ project, client, $, directory, worktree }) => {
  return {
    // === Hooks de eventos ===
    event: async ({ event }) => {
      if (event.type === "session.idle") {
        await $`osascript -e 'display notification "Sesión completada" with title "opencode"'`
      }
    },

    "tool.execute.before": async (input, output) => {
      if (input.tool === "read" && output.args.filePath.includes(".env")) {
        throw new Error("Bloqueado: lectura de .env")
      }
    },

    "shell.env": async (input, output) => {
      output.env.MY_API_KEY = process.env.MY_API_KEY!
      output.env.PROJECT_ROOT = input.cwd
    },

    // === Tools personalizadas inyectadas ===
    tool: {
      mytool: tool({
        description: "Tool desde plugin",
        args: { foo: tool.schema.string() },
        async execute(args, ctx) {
          return `Hola ${args.foo} desde ${ctx.directory}`
        }
      })
    }
  }
}
```

**Eventos disponibles**:
- Comandos: `command.executed`
- Archivos: `file.edited`, `file.watcher.updated`
- Instalación: `installation.updated`
- LSP: `lsp.client.diagnostics`, `lsp.updated`
- Mensajes: `message.part.removed/updated`, `message.removed/updated`
- Permisos: `permission.asked`, `permission.replied`
- Servidor: `server.connected`
- Sesión: `session.created/compacted/deleted/error/idle/status/updated`
- Todo: `todo.updated`
- Shell: `shell.env`
- Herramientas: `tool.execute.before/after`
- TUI: `tui.prompt.append`, `tui.command.execute`, `tui.toast.show`

**Cargar plugin**:
```jsonc
{
  "plugin": [
    "./plugins/my-local-plugin.ts",
    "@user/opencode-some-plugin"
  ]
}
```

---

## 15. Themes personalizados

`~/.config/opencode/themes/my-theme.json` o `.opencode/themes/my-theme.json`:

```json
{
  "$schema": "https://opencode.ai/theme.json",
  "defs": {
    "rosewater": "#f5e0dc",
    "primary": "#cba6f7"
  },
  "theme": {
    "primary":   { "dark": "primary", "light": "#1e66f5" },
    "secondary": "rosewater",
    "background": "none",
    "error": 196,
    "success": "#a6e3a1"
  }
}
```

Formatos: hex `#fff`, ANSI 0-255, refs por nombre, `{dark, light}` variants, `"none"` para heredar terminal.

---

## 16. Red / Proxy / TLS

```bash
# Proxy
export HTTPS_PROXY=https://user:pass@proxy.example.com:8080
export HTTP_PROXY=http://proxy.example.com:8080
export NO_PROXY=localhost,127.0.0.1   # crítico para server local

# CA personalizada
export NODE_EXTRA_CA_CERTS=/path/to/ca-cert.pem
```

Para auth NTLM/Kerberos → usa un LLM gateway intermedio.

---

## 17. Servidor (`opencode serve`)

```bash
opencode serve \
  --port 4096 \
  --hostname 127.0.0.1 \
  --mdns \
  --mdns-domain local \
  --cors https://my-ui.example.com
```

**Autenticación**:
```bash
export OPENCODE_SERVER_PASSWORD=supersecret
export OPENCODE_SERVER_USERNAME=opencode  # default
```

**Endpoints clave** (OpenAPI 3.1 en `/doc`):
- `GET /global/health` · `GET/POST /session` · `POST /session/:id/message`
- `POST /session/:id/prompt_async` · `POST /session/:id/shell`
- `GET /find/file` · `GET /find/symbol` · `GET /file/content`
- `GET /config` · `GET /provider` · `GET /agent` · `GET /command`
- `GET /lsp` · `GET /formatter` · `GET /mcp`
- `GET /event` (SSE/WS para eventos en vivo)

---

## 18. SDK JS/TS

```bash
npm install @opencode-ai/sdk
```

```typescript
// Servidor + cliente embebido
import { createOpencode } from "@opencode-ai/sdk"
const { client } = await createOpencode({
  hostname: "127.0.0.1",
  port: 4096,
  model: "anthropic/claude-sonnet-4-5"
})

// Cliente conectado a servidor existente
import { createOpencodeClient } from "@opencode-ai/sdk"
const client = createOpencodeClient({ baseUrl: "http://localhost:4096" })

// Uso
await client.global.health()
const session = await client.session.create({ body: { title: "deploy" } })
await client.session.message({
  path: { id: session.data.id },
  body: { parts: [{ type: "text", text: "Analiza el repo" }] }
})
const results = await client.find.text({ query: { pattern: "TODO" } })
```

---

## 19. ACP — Integración con editores

`opencode acp` → arranca subproceso JSON-RPC sobre stdio.

### Zed (`~/.config/zed/settings.json`)
```json
{
  "agent_servers": {
    "OpenCode": { "command": "opencode", "args": ["acp"] }
  }
}
```

### JetBrains (`acp.json`)
```json
{
  "agent_servers": {
    "OpenCode": { "command": "/absolute/path/bin/opencode", "args": ["acp"] }
  }
}
```

### Neovim (Avante.nvim)
```lua
{
  acp_providers = {
    ["opencode"] = {
      command = "opencode",
      args = { "acp" },
      env = { OPENCODE_API_KEY = os.getenv("OPENCODE_API_KEY") }
    }
  }
}
```

### CodeCompanion.nvim
```lua
require("codecompanion").setup({
  interactions = {
    chat = {
      adapter = { name = "opencode", model = "claude-sonnet-4" }
    }
  }
})
```

---

## 20. Troubleshooting (cheat-sheet)

| Síntoma | Solución |
|---|---|
| No inicia | `opencode --print-logs` · `opencode upgrade` · revisar `~/.local/share/opencode/log/` |
| Logs detallados | `opencode --log-level DEBUG` |
| Auth falla | `/connect` de nuevo · verificar API key · revisar firewall |
| Modelo no disponible | Verificar formato `provider/model` · revisar suscripción |
| `AI_APICallError` | `rm -rf ~/.cache/opencode` y reiniciar |
| Provider corrupto | `rm -rf ~/.local/share/opencode` y `/connect` de nuevo |
| Copy/paste roto en Linux | `apt install xclip` (X11) · `apt install wl-clipboard` (Wayland) · `apt install xvfb` (headless) |
| Skill no aparece | `SKILL.md` en MAYÚSCULAS · frontmatter con `name`+`description` · nombre coincide con carpeta · no esté `deny` |
| Plugin no carga | Revisar export · ruta en `plugin[]` · logs con `--log-level DEBUG` |

---

## 21. Checklist de configuración ULTRA POTENTE

Cuando quieras estrujar OpenCode al máximo:

- [ ] Crear `opencode.json` con `$schema` y `model` por defecto
- [ ] Definir `small_model` para tareas ligeras (ahorra coste)
- [ ] Configurar `permission` granular con whitelists explícitas para `bash` y `edit`
- [ ] Crear `AGENTS.md` con `/init` y refinarlo
- [ ] Definir 2-3 agentes custom: `reviewer`, `architect`, `tester`
- [ ] Añadir slash commands para tareas frecuentes (`/test`, `/deploy`, `/lint`)
- [ ] Configurar 1-2 MCP servers (filesystem, sentry, etc.)
- [ ] Crear al menos 1 skill reutilizable (release, db-migration, etc.)
- [ ] Habilitar formatter del proyecto (prettier/biome/ruff)
- [ ] Configurar LSP del lenguaje principal
- [ ] Instalar plugins del ecosistema relevantes (ver sección 22)
- [ ] Configurar variables de entorno en `shell.env` plugin (no en config plano)
- [ ] Usar `{env:VAR}` y `{file:./prompt.md}` para no hardcodear secretos/prompts largos
- [ ] Activar `share: "manual"` para control explícito
- [ ] Probar `opencode serve` + SDK para automatización
- [ ] Integrar con editor vía ACP (Zed/JetBrains/Neovim)

---

## 22. Ecosistema recomendado (plugins de comunidad)

| Plugin | Para qué |
|---|---|
| `opencode-openai-codex-auth` | Usar ChatGPT Plus/Pro en vez de API credits |
| `opencode-gemini-auth` | Usar plan Gemini en vez de API |
| `opencode-dynamic-context-pruning` | Optimizar tokens eliminando resultados obsoletos |
| `opencode-vibeguard` | Redactar secretos/PII antes de mandar al LLM |
| `opencode-websearch-cited` | Web search nativa con citas |
| `opencode-pty` | Ejecutar procesos en background con TTY |
| `opencode-shell-strategy` | Evitar bloqueos en comandos TTY-dependientes |
| `opencode-notificator` / `opencode-notifier` | Notificaciones desktop |
| `opencode-supermemory` | Memoria persistente entre sesiones |
| `opencode-scheduler` | Jobs recurrentes (cron) |
| `opencode-worktree` | Git worktrees sin fricción |
| `opencode-background-agents` | Delegación async estilo Claude Code |
| `oh-my-opencode` | Pack completo: agentes, tools LSP/AST/MCP, compat Claude |
| `opencode-morph-plugin` | Fast Apply edits + WarpGrep |

Lista completa: https://github.com/awesome-opencode/awesome-opencode · https://opencode.cafe

---

## 23. Cuándo usar este skill

Invócame cuando el usuario:

- Pregunte "cómo configuro opencode"
- Quiera afinar permisos, agentes, modelos
- Necesite integrar un proveedor LLM nuevo (local o remoto)
- Quiera crear comandos, skills, tools o plugins
- Necesite integrar con Zed/JetBrains/Neovim
- Tenga errores y haya que depurar
- Quiera automatizar con SDK o servidor HTTP
- Pida "configura opencode al máximo" / "skill avanzado" / "potenciar opencode"

---

### Fuentes oficiales (todas en español)

- https://opencode.ai/docs/es/config/
- https://opencode.ai/docs/es/providers/
- https://opencode.ai/docs/es/network/
- https://opencode.ai/docs/es/troubleshooting/
- https://opencode.ai/docs/es/tools/
- https://opencode.ai/docs/es/rules/
- https://opencode.ai/docs/es/agents
- https://opencode.ai/docs/es/models/
- https://opencode.ai/docs/es/themes/
- https://opencode.ai/docs/es/commands/
- https://opencode.ai/docs/es/formatters/
- https://opencode.ai/docs/es/permissions/
- https://opencode.ai/docs/es/lsp/
- https://opencode.ai/docs/es/mcp-servers/
- https://opencode.ai/docs/es/acp/
- https://opencode.ai/docs/es/skills/
- https://opencode.ai/docs/es/custom-tools/
- https://opencode.ai/docs/es/sdk/
- https://opencode.ai/docs/es/server/
- https://opencode.ai/docs/es/ecosystem/
- https://opencode.ai/docs/es/plugins/
