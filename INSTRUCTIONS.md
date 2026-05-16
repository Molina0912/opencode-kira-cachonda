# SOLUCION RAPIDA - OPENCODE NO INICIA

## EL ERROR

```
Error: 4 of 5 requests failed: 
  - config.providers: Unexpected server error
  - provider.list: Unexpected server error
  - app.agents: Unexpected server error
  - config.get: Unexpected server error
```

## CAUSA PRINCIPAL

El servidor de OpenCode no puede inicializar. Causas comunes:
1. **Config inválida** - campos mal escritos o tipos incorrectos
2. **60+ archivos en `instructions`** - esto puede causar timeouts
3. **Modelo no disponible** - `minimax/MiniMax-M2.7` puede no estar configurado
4. **Cache corrupto** - necesita limpieza

---

## SOLUCION 1: CONFIG MINIMA (MAS RAPIDO)

Crea un archivo `opencode.jsonc` en tu proyecto con ESTE contenido:

```json
{
  // CONFIGURACION MINIMA - DEBE FUNCIONAR
  // Copia este contenido exacto
  // IMPORTANTE: incluye el $schema para validación del editor
  
  // DECLARA EL SCHEMA (esto es OBLIGATORIO para que funcione bien)
  
  // PERMISOS BASICOS
  permission: {
    read: allow,
    edit: allow,
    bash: { *: allow },
    glob: allow,
    grep: allow,
    list: allow,
    task: allow,
    todowrite: allow,
    question: allow,
    webfetch: allow,
    websearch: allow,
    external_directory: { *: allow },
    lsp: allow
  },
  
  // TU MODELO - USA EL QUE TENGAS CONFIGURADO
  // Opciones comunes:
  //   - anthropic/claude-sonnet-4-5
  //   - openai/gpt-4o  
  //   - google/gemini-2.5-flash
  //   - opencode/kimi-k2
  // COMENTA O BORRA ESTA LINEA SI NO TIENES EL MODELO MINIMAX
  model: min-max/MiniMax-M2.7
}
```

Guarda como `opencode.jsonc` (o `opencode.json` si prefieres sin comentarios).

---

## SOLUCION 2: LIMPIAR CACHE

Ejecuta estos comandos en PowerShell (como Admin):

```powershell
# Limpiar cache de OpenCode
Remove-Item -Recurse -Force $env:USERPROFILE/.cache/opencode -ErrorAction SilentlyContinue

# Limpiar datos locales (reset completo)
Remove-Item -Recurse -Force $env:USERPROFILE/.local/share/opencode -ErrorAction SilentlyContinue

# Ver logs (después de intentar iniciar)
Get-ChildItem $env:USERPROFILE/.local/share/opencode/log/*.log | Sort-Object LastWriteTime -Descending | Select-Object -First 3
```

---

## SOLUCION 3: REVISAR TU PROVIDER

Abre OpenCode y ejecuta:
```
/connect
```

Selecciona tu provider (OpenAI, Anthropic, etc.) y verifica:
1. Que tienes API key configurada
2. Que el modelo que usas está disponible para ese provider

Si no tienes provider configurado, OpenCode no puede iniciar.

---

## SOLUCION 4: USAR ESCAPE HATCH

Si la config está tan rota que ni inicia, usa variables de entorno:

```bash
# Windows (CMD)
set OPENCODE_DISABLE_PROJECT_CONFIG=1
opencode

# Windows (PowerShell)
$env:OPENCODE_DISABLE_PROJECT_CONFIG=1
opencode

# Linux/Mac
OPENCODE_DISABLE_PROJECT_CONFIG=1 opencode
```

Esto ignora tu `opencode.json` local y usa solo la config global.

---

## SI SIGUE SIN FUNCIONAR

1. **Revisa los logs**:
   - Windows: `%USERPROFILE%/.local/share/opencode/log/`
   - Mac/Linux: `~/.local/share/opencode/log/`

2. **Ejecuta con debug**:
   ```
   opencode --log-level DEBUG
   ```

3. **Reporta el error** en:
   - GitHub: https://github.com/anomalyco/opencode/issues
   - Discord: https://opencode.ai/discord

---

## NOTA SOBRE TU PROYECTO

Tu proyecto `adadas v2` tiene configs muy complejas:
- 60+ archivos en `instructions`
- 14+ agents custom
- Múltiples paths a archivos locales (`~/rules/`, etc.)

Esto NO es problema cuando OpenCode SÍ inicia, pero puede causar timeouts durante la carga inicial.

**Después de que funcione**, puedes incrementar la complejidad gradualmente.

---

## VERIFICACION

Después de aplicar los cambios:

1. Cierra completamente OpenCode
2. Borra la cache (`~/.cache/opencode`)
3. Inicia con: `opencode --log-level DEBUG`
4. Mira los logs para confirmar que inicia bien

Si ves `Server started` o similar en los logs, ¡funciona!