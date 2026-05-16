# no-duplicate-code rule

// 📦 depende de: [[zero-errors]], [[module-isolation]]
// 📤 exporta a: [[code-complexity-limit]]

## filosofia

"el codigo duplicado es codigo technical debt. si ves logica repetida, refactorizala a una funcion/componente reutilizable."

## limites absolutos

| metrica                              | limite       |
| ------------------------------------ | ------------ |
| lineas duplicadas en un archivo      | 0            |
| funciones con logica identica        | 0            |
| componentes con markup similar       | refactorizar |
| configuraciones repetidas            | centralizar  |

## casos proibidos

```
❌ logica identical en multiples funciones
❌ markup/syntax repetido en componentes
❌ constantes duplicadas en multiples archivos
❌ configuraciones copy-pasteadas
```

## application

### antes de escribir codigo nuevo
```
□ ya existe algo similar en el proyecto?
□ puedo ampliar lo existente en lugar de crear nuevo?
□ es demasiado especifico para reutilizar?
```

### al detectar duplicacion
```
□ extraer a funcion helper/componente
□ crear modulo compartido si es cross-archivo
□ usar herencia/composicion cuando aplique
□ buscar el patron en archivos existentes antes de crear
```

## checklist de verificacion

### seccion a: deduccion
```
□ Busco en el proyecto antes de escribir codigo nuevo?
□ Hay funciones existentes que puedo reutilizar/ampliar?
□ El codigo sigue el principio DRY?
```

### seccion b: refactorizacion
```
□ Logica duplicada extraida a funcion helper?
□ Componente compartido creado si es cross-archivo?
□ Configuraciones centralizadas?
```

### seccion c: excepciones documentadas
```
□ Test fixtures con setup especifico? (excepcion aceptable)
□ Configuraciones de dominio claramente aisladas? (excepcion aceptable)
□ Codigo generado automaticamente? (excepcion aceptable)
```

## verification final

```
╔═══════════════════════════════════════════════════════════════╗
║  SECCION A - Deduccion:     [ ] pass [ ] fail                ║
║  SECCION B - Refactor:     [ ] pass [ ] fail                ║
║  SECCION C - Excepciones:  [ ] pass [ ] fail                ║
║                                                               ║
║  result: [ ] todos pass - kein codigo duplicado              ║
║          [ ] failed - refactorizar antes de commitear        ║
╚═══════════════════════════════════════════════════════════════╝
```

## tooling

- **grep**: buscar duplicados `grep -r "functionName" --include="*.ts"`
- **astyle / prettier**: formateo consistente
- **eslint-plugin-duplication**: deteccion automatica

---

✅ reglas aplicadas: deduccion_previa + refactorizacion_automatica + excepciones_documentadas