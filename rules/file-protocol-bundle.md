# REGLA: Bundled JS para file:// Protocolo

// 📦 depende de: [[zero-errors]], [[nomenclatura-minusculas]]

## filosofia

**ES Modules con `import/export` requieren un servidor HTTP debido a CORS. Para compatibilidad total con `file://`, todo el JavaScript debe estar en un único archivo bunduleado sin sintaxis de módulos.**

## el problema

```
file:///ruta/al/proyecto/index.html
└── <script type="module" src="js/main.js">
    └── import { x } from "./engine/physics.js"
           ↑ BLOQUEADO POR CORS: file:// no tiene concepto de CORS
```

Los navegadores bloquean ES Modules con `file://` por CORS:

```
Access to script at 'file:///...' has been blocked by CORS policy:
Cross origin requests are only supported for protocol schemes:
chrome, chrome-extension, chrome-untrusted, data, http, https
```

## la solucion: Bundling

### para proyectos pequenos (< 2000 lineas):

```html
<!-- ❌ PROHIBIDO - ES Modules con file:// -->
<script type="module" src="js/main.js"></script>

<!-- ✅ REQUERIDO - Inline o Bundle sin Módulos -->
<script src="js/bundle.js"></script>
```

### estructura de bundle.js

```javascript
(function() {
    'use strict';

    // Todas las clases y funciones en un solo archivo
    // SIN import/export, SIN type="module"

    class player { ... }
    class enemy { ... }
    class level { ... }

    // Inicializacion al final
    window.addEventListener('DOMContentLoaded', () => {
        new game();
    });

})();
```

### para proyectos grandes (>= 2000 lineas):

Requiere build tool:

| Herramienta       | Comando                                              |
| ----------------- | ---------------------------------------------------- |
| esbuild           | `esbuild js/main.js --bundle --outfile=js/bundle.js` |
| rollup            | `rollup main.js --file=bundle.js`                    |
| vite (dev server) | `vite --port 3000`                                   |

## checklist para compatibilidad file://

```
□ Sin `type="module"` en HTML
□ Sin `import` en archivos JavaScript
□ Sin `export` en archivos JavaScript
□ Todas las clases/funciones en un archivo o via Build-Tool
□ `<script src="bundle.js">` en vez de `<script type="module">`
```

## estructura del proyecto (bundle)

```
proyecto/
├── index.html              # <script src="js/bundle.js">
├── styles/
│   └── main.css
└── js/
    ├── bundle.js          # Todos los modulos combinados
    └── README.md          # Nota: Sin ES Modules
```

## anti-pattern (prohibido)

```javascript
// ❌ PROHIBIDO - no funciona con file://
import { physics } from './physics.js';
export class player { ... }

// ✅ CORRECTO - todo en un solo archivo
class physics { ... }
class player { ... }
```

---

✅ reglas aplicadas: bundle_para_file_protocol + sin_import_export
