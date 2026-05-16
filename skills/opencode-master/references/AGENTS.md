# Proyecto — Reglas para OpenCode

Este archivo se inyecta automáticamente en el contexto del LLM en cada sesión.

## Stack

- TypeScript estricto
- Node 20+ / Bun
- Tests con Vitest
- Lint: ESLint + Prettier
- Package manager: pnpm

## Convenciones de código

- Imports relativos dentro del mismo paquete, absolutos entre paquetes
- Sin `any` salvo justificado con comentario `// TS-ESCAPE: motivo`
- Errores siempre con tipo (clase que extiende `Error`)
- Async/await siempre, evita `.then()` encadenado
- Funciones puras > métodos con estado

## Estructura

- `src/` código de aplicación
- `tests/` tests unitarios e integración
- `infra/` IaC (Terraform/Pulumi)
- `docs/` documentación técnica y ADRs

## Carga lazy de reglas detalladas

CRÍTICO: Cuando encuentres una referencia tipo `@docs/foo.md`, usa `read` para cargarla solo si es relevante al task actual. NO precargues todo.

Reglas modulares disponibles:
- TypeScript style: @docs/typescript-style.md
- React patterns: @docs/react-patterns.md
- API design: @docs/api-design.md
- Testing guidelines: @docs/testing.md
- Security checklist: @docs/security.md

## Comandos clave

- `pnpm test` — tests
- `pnpm lint` — lint
- `pnpm build` — build producción
- `pnpm dev` — modo desarrollo

## Lo que NUNCA hacer

- No hagas `git push` sin permiso explícito
- No hagas `rm -rf`
- No leas ni escribas archivos `.env*`
- No commitees secretos, ni siquiera en branches temporales
- No instales paquetes sin justificar la razón en el commit message
