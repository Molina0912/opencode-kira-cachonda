# REGLA: Nomenclatura Exclusivamente en Minúsculas

// 📦 depende de: [[zero-errors]]

## filosofía

**Solo minúsculas. Sin excepciones. Siempre.**

El camelCase, PascalCase, kebab-case (en nombres), SCREAMING_SNAKE_CASE son prohibidos.

## razones

- Consistencia visual absoluta
- No ambigüedad entre archivos y símbolos
- Compatibilidad cross-platform (case-insensitive FS en Windows/macOS)
- Lectura más rápida (no hay que decodificar casing)
- Eliminación de debates de estilo tontos

## lo que se prohibe

### Nombres de archivos

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
UserService.ts                  user-service.ts
authMiddleware.ts               auth-middleware.ts
helper.utils.ts                 helper-utils.ts
MyClass.js                      my-class.js
config.JSON                     config.json
APIConnector.ts                 api-connector.ts
```

### Nombres de variables, funciones, métodos

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
const userName                  const username
let isValid                     let isvalid
const maxCount                  const maxcount
function calculateTotal()       function calculate_total()
function getUserById()           function get_user_by_id()
```

### Clases (NUNCA usar clases en nuevo código)

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
class PlayerController          class player_controller
class EnemyManager              NO USAR CLASES
```

### Constantes

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
const MAX_SIZE = 100             const max_size = 100
const API_KEY = 'xxx'            const api_key = 'xxx'
const DEFAULT_TIMEOUT           const default_timeout
```

### Imports/Exports

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
import { UserService }          import { user_service }
export default function foo()  export function foo()
export { validateUser }         export { validate_user }
```

### URLs y paths

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
https://API.MyService.com       https://api.myservice.com
./components/Header.tsx         ./components/header.tsx
/assets/images/UserIcon.png     /assets/images/user-icon.png
```

### Strings de configuración

```
❌ PROHIBIDO                    ✅ OBLIGATORIO
─────────────────────────────────────────────────
{ "userName": "john" }          { "username": "john" }
{ "isActive": true }            { "isactive": true }
```

## checklist de verificacion

```
□ ¿Nombre de archivo todo en minúsculas?
□ ¿Carpetas todas en minúsculas?
□ ¿Variables en minúsculas?
□ ¿Funciones en minúsculas con underscores?
□ ¿Constantes en minúsculas?
□ ¿No hay camelCase en ningún símbolo?
□ ¿No hay PascalCase en nombres?
□ ¿URLs en minúsculas?
□ ¿Keys de JSON en minúsculas?
□ ¿Strings de configuración en minúsculas?
```

## como corregir automaticamente

### Bash (Linux/macOS/Windows Git Bash)

```bash
# Renombrar archivos a minúsculas
find . -type f -name '*[A-Z]*' | while read f; do
    mv "$f" "$(echo "$f" | tr 'A-Z' 'a-z')"
done

# Renombrar carpetas a minúsculas
find . -type d -name '*[A-Z]*' | sort -r | while read d; do
    mv "$d" "$(echo "$d" | tr 'A-Z' 'a-z')"
done
```

### PowerShell (Windows)

```powershell
# Archivos
Get-ChildItem -Recurse -File | Where-Object { $_.Name -cmatch '[A-Z]' } | ForEach-Object {
    Rename-Item $_.FullName $_.Name.ToLower()
}

# Carpetas
Get-ChildItem -Recurse -Directory | Where-Object { $_.Name -cmatch '[A-Z]' } | Sort-Object { $_.FullName.Length } -Descending | ForEach-Object {
    Rename-Item $_.FullName $_.Name.ToLower()
}
```

### ESLint rule (en tu .eslintrc)

```json
{
  "rules": {
    "no-tabs": "error",
    "quote-props": ["error", "as-needed"],
    "id-blacklist": ["^[A-Z]", "^[a-z]+[A-Z]"]
  }
}
```

## regex para detectar violaciones

```
# Detectar camelCase en código
[A-Z][a-z]+[A-Z]

# Detectar PascalCase (inicio con mayúscula)
^[A-Z][a-zA-Z]*\.(js|ts|tsx)$

# Detectar SCREAMING_SNAKE_CASE
[A-Z][A-Z_]+[A-Z]
```

## excepciones aceptadas

| contexto                          | razon                       | ejemplo                       |
| --------------------------------- | --------------------------- | ----------------------------- |
| Constantes de entorno de terceros | API externa requiere casing | `process.env.OAUTH_CLIENT_ID` |
| Keys de APIs externas             | datos de terceros           | `stripe_customer_id`          |
| Generaciones automaticas          | output de tool              | output de parser generator    |
| Migraciones legacy                | no romper existentes        | mantener estado actual        |

## senales de violacion (revision rapida)

```
- Archivos .ts/.js/.tsx con nombre en PascalCase
- Constantes en MAYUSCULAS
- Nombres de variables en camelCase
- Clases declaradas con class Xxx
- Imports con mayúsculas en paths
```

## verificacion en CI/CD

```yaml
# .github/workflows/lint.yml
- name: Check lowercase filenames
  run: |
    ! find . -type f -name '*[A-Z]*' | grep -E '\.(ts|js|tsx|jsx)$'
```

---

✅ aplica: consistencia_absoluta + zero_debates + cross_platform
