# 🚀 OpenCode Master Skill — Pack Completo

Pack de configuración **ultra potente** para [OpenCode](https://opencode.ai) basado en la documentación oficial completa en español (22 páginas consolidadas).

## 📦 Contenido del pack

```
opencode-master-skill/
├── README.md                            ← este archivo
├── AGENTS.md                            ← reglas del proyecto (instalar en raíz)
├── skills/
│   └── opencode-master/
│       └── SKILL.md                     ← ★ EL SKILL PRINCIPAL ★
├── agents/
│   ├── reviewer.md                      ← agente revisor (solo lectura)
│   └── architect.md                     ← agente arquitecto (solo lectura)
├── commands/
│   ├── test.md                          ← /test — run tests con análisis
│   └── deploy-check.md                  ← /deploy-check — checklist pre-deploy
└── examples/
    └── opencode.json                    ← config completa lista para producción
```

## 🛠️ Instalación

### Opción A — Global (todos los proyectos)

```bash
# Crear estructura global
mkdir -p ~/.config/opencode/{skills/opencode-master,agents,commands}

# Copiar el skill maestro
cp skills/opencode-master/SKILL.md ~/.config/opencode/skills/opencode-master/

# Copiar agentes
cp agents/*.md ~/.config/opencode/agents/

# Copiar comandos
cp commands/*.md ~/.config/opencode/commands/

# Copiar config base (¡personaliza antes!)
cp examples/opencode.json ~/.config/opencode/opencode.json
```

### Opción B — Por proyecto

```bash
cd tu-proyecto/
mkdir -p .opencode/{skills/opencode-master,agents,commands}

cp /ruta/opencode-master-skill/skills/opencode-master/SKILL.md .opencode/skills/opencode-master/
cp /ruta/opencode-master-skill/agents/*.md .opencode/agents/
cp /ruta/opencode-master-skill/commands/*.md .opencode/commands/
cp /ruta/opencode-master-skill/AGENTS.md ./
cp /ruta/opencode-master-skill/examples/opencode.json ./
```

## 🎯 Uso

### 1. Invocar el skill maestro

Dentro de OpenCode, cualquier agente puede cargarlo:

```
skill({ name: "opencode-master" })
```

O simplemente preguntando: *"carga el skill opencode-master y configúrame el proyecto"*.

### 2. Usar los agentes especializados

```
/agent reviewer    # delega revisión de código (solo lectura)
/agent architect   # propone diseño y ADRs (solo lectura)
```

### 3. Slash commands

```
/test              # corre tests y propone fixes
/deploy-check production
```

## 📋 Qué cubre el skill (resumen)

| # | Sección |
|---|---|
| 1 | Jerarquía de config y archivos clave |
| 2 | `opencode.json` plantilla completa |
| 3 | 75+ proveedores LLM (cloud + locales + custom) |
| 4 | Modelos: selección, variantes, razonamiento |
| 5 | Agentes integrados + creación manual |
| 6 | Permisos granulares (allow/ask/deny + wildcards) |
| 7 | Herramientas integradas |
| 8 | Custom tools (TS/JS, Python via Bun) |
| 9 | MCP servers (local + remoto + OAuth) |
| 10 | LSP (33+ lenguajes auto-detectados) |
| 11 | Formatters (24+ integrados) |
| 12 | Slash commands con `$ARGUMENTS`, `!\`bash\``, `@file` |
| 13 | AGENTS.md + Skills (descubrimiento, validación) |
| 14 | Plugins (eventos, hooks, tools inyectadas) |
| 15 | Themes personalizados |
| 16 | Proxy, certificados, red empresarial |
| 17 | Servidor HTTP + endpoints |
| 18 | SDK JS/TS |
| 19 | ACP: Zed, JetBrains, Neovim, CodeCompanion |
| 20 | Troubleshooting cheatsheet |
| 21 | Checklist de optimización |
| 22 | Plugins recomendados del ecosistema |
| 23 | Cuándo invocar el skill |

## 🔗 Fuentes oficiales

Todo el contenido proviene de https://opencode.ai/docs/es/ (config, providers, network, troubleshooting, tools, rules, agents, models, themes, commands, formatters, permissions, lsp, mcp-servers, acp, skills, custom-tools, sdk, server, ecosystem, plugins).

## ✅ Checklist post-instalación

- [ ] `opencode --version` funciona
- [ ] `/connect` configurado al menos 1 proveedor
- [ ] `opencode.json` personalizado (API keys vía `{env:...}`)
- [ ] `AGENTS.md` adaptado al stack del proyecto
- [ ] Probado `skill({ name: "opencode-master" })` desde el agente
- [ ] Permisos `bash` y `edit` revisados (no permisos demasiado abiertos)
- [ ] LSP del lenguaje principal activo
- [ ] Formatter detectado y funcionando
- [ ] Al menos 1 slash command propio
- [ ] Backup de `~/.local/share/opencode/auth.json` (no commitear)

---

**Licencia**: MIT · **Compatibilidad**: OpenCode 1.1.1+
