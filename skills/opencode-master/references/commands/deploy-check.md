---
description: Checklist pre-deploy completo
agent: plan
subtask: true
---

Verifica que el proyecto está listo para deploy. NO ejecutes el deploy real.

## Estado actual

Branch: !`git branch --show-current`
Cambios sin commit: !`git status --porcelain`
Últimos commits: !`git log --oneline -5`
Tests: !`npm test 2>&1 | tail -20`
Lint: !`npm run lint 2>&1 | tail -20`
Build: !`npm run build 2>&1 | tail -20`

## Genera checklist:

- [ ] Branch limpia (sin cambios sin commit)
- [ ] En `main` o branch de release
- [ ] Tests pasando
- [ ] Lint sin errores
- [ ] Build exitoso
- [ ] CHANGELOG actualizado
- [ ] Version bumpeada en package.json
- [ ] Variables de entorno de producción documentadas
- [ ] Migraciones DB necesarias identificadas
- [ ] Plan de rollback claro

Entorno objetivo: $1 (ej. staging, production)
