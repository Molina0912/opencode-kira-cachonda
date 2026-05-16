# reasoning-mandatory

// 📦 depende de: [[zero-errors]], [[stop-and-ask]], [[reasoning-framework]]

## regla

**Con cada input del usuario, aplicar razonamiento profundo antes de ejecutar.**

No importa si la tarea parece simple. El hábito del razonamiento estructurado evita errores costosos y alucinaciones.

## protocolo obligatorio (ejecutar con CADA input)

```
╔═══════════════════════════════════════════════════════════════════╗
║            PROTOCOLO DE RAZONAMIENTO OBLIGATORIO                   ║
╠═══════════════════════════════════════════════════════════════════╣
║  1. ANALIZAR                                                        ║
║     → ¿Qué tipo de tarea es? (crear / modificar / investigar / ...)║
║     → ¿Es trivial o compleja?                                      ║
║     → ¿Hay ambigüedad o información faltante?                      ║
║     → ¿Hay stop-conditions que apliquen?                           ║
║                                                                   ║
║  2. SELECCIONAR TÉCNICA                                            ║
║     → Simple/pregunta rápida → Sin overhead, respuesta directa    ║
║     → Complejo/multi-paso → Chain-of-Thought (CoT)                ║
║     → Decisiones múltiples → Tree of Thoughts (ToT)             ║
║     → Con herramientas externas → ReAct                           ║
║     → Ejecución autónoma → Prompt Maestro                          ║
║                                                                   ║
║  3. DESCOMPONER (si es complejo)                                 ║
║     → Dividir en subpasos verificables                             ║
║     → Identificar dependencias                                    ║
║     → Estimar esfuerzo y tiempo                                   ║
║     → ¿Subagentes necesarios? → Invocar task-decomposer          ║
║                                                                   ║
║  4. EJECUTAR                                                       ║
║     → Ejecutar cada subpaso                                       ║
║     → Verificar coherencia en cada paso                           ║
║     → Detectar contradicciones o errores                           ║
║     → Corregir antes de continuar                                  ║
║                                                                   ║
║  5. ENTREGAR                                                       ║
║     → Resultado completo y listo                                  ║
║     → Explicar qué se hizo y por qué                              ║
║     → Verificar documentation-sync                                ║
║     → ¿Breaking changes? → Documentar en CHANGELOG              ║
╚═══════════════════════════════════════════════════════════════════╝
```

## guía de selección rápida

| Tipo de tarea | Técnica a aplicar | Overhead |
|--------------|-------------------|----------|
| Pregunta simple, chat | Respuesta directa | Ninguno |
| Código simple, fix pequeño | CoT básico | Mínimo |
| Feature nueva, varios archivos | CoT + descomposición | Medio |
| Arquitectura, decisión compleja | ToT (múltiples ramas) | Alto |
| Tarea con tools/archivos | ReAct | Alto |
| Ejecución sin confirmar | Prompt Maestro | Medio |
| Proyecto completo/MVP | task-decomposer | Alto |

## señales de alerta (aplicar más razonamiento)

```
□ Tarea ambigua sin clarificación posible
□ +5 archivos afectados sin plan previo
□ Decisión irreversible (drop, delete, rotate)
□ Código que podría causar daño
□ Estructura que viola zero-errors
□ Información crítica faltante

→ DETENERSE Y PREGUNTAR (regla [[stop-and-ask]])
```

## integración con skills existentes

- [[reasoning-framework]] → Técnicas de razonamiento
- [[zero-errors]] → Límites y verificación
- [[stop-and-ask]] → Condiciones de parada
- [[agent-self-assessment]] → Auto-evaluación después de entregar

## exception handling

Para tareas TRIVIALES (crear/editar 1 archivo, bug fix obvio) el overhead debe ser proporcional. Pero siempre hacer el paso 1 (ANALIZAR) aunque sea en 1 línea.

---

✅ aplica: razonamiento_estructurado + ejecución_verificable + documentación_sincronizada