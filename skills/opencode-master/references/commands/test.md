---
description: Ejecuta tests con cobertura y propone fixes para fallos
agent: build
---

Ejecuta la suite de tests del proyecto con cobertura completa.

Resultados actuales:
!`npm test -- --coverage 2>&1 | tail -100`

Estado de git:
!`git status --porcelain`

Analiza los fallos y:
1. Identifica el archivo/línea exacta del fallo
2. Explica la causa raíz
3. Propón un fix concreto (sin aplicarlo aún)
4. Sugiere tests adicionales para evitar regresiones

Argumentos extra del usuario: $ARGUMENTS
