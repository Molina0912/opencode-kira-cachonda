---
name: reasoning-framework
description: Marco de razonamiento lógico profundo, MVP, RAG y PRD para ejecución de tareas complejas. Usa cuando el usuario pida razonar paso a paso, construir un MVP, diseñar arquitectura RAG, o crear un PRD. Palabras clave: deep reasoning, chain-of-thought, MVP, RAG, PRD, prompt maestro, autonomous execution.
---

# Reasoning Framework — Deep Reasoning, MVP, RAG y PRD

Marco completo para razonamiento lógico profundo, validación de productos y arquitecturas de IA.

## 1. RAZONAMIENTO LÓGICO PROFUNDO

### Cuándo usar este skill

- Problemas complejos de lógica, matemáticas o código multi-paso
- El usuario pide "razonar paso a paso" o "pensar profundamente"
- Tareas ambiguas que requieren descomposición antes de ejecutar
- Decisiones con múltiples variables y dependencias

### Tipos de Razonamiento

| Tipo |Descripción | Cuándo usarlo |
|------|------------|--------------|
| **Deductivo** | De premisas generales a conclusiones específicas (A→B, A, entonces B) | Reglas de negocio, validaciones lógicas |
| **Inductivo** | De ejemplos específicos a patrones generales | Clasificación, predicción de tendencias |
| **Abductivo** | Infiere la hipótesis más probable para explicar una observación | Diagnóstico, detección de anomalías |
| **Analógico** | Transfiere soluciones de un dominio conocido a uno nuevo | Creatividad, diseño de soluciones |

### Técnicas de Razonamiento Profundo

#### Chain-of-Thought (CoT)
```
Instrucción: "Razona paso a paso antes de responder."
```
El modelo descompone el problema en pasos intermedios verificables.

#### Tree of Thoughts (ToT)
El modelo genera múltiples ramas de razonamiento y evalúa cada una antes de elegir.

#### Self-Consistency
Se generan N razonamientos independientes y se selecciona la respuesta más frecuente.

#### ReAct
El modelo alterna entre:
- **Reason**: Pensar qué hacer
- **Act**: Ejecutar con herramientas
- **Observe**: Observar resultado
- Continuar hasta completar

#### Extended Thinking
El modelo dedica tokens adicionales a un "scratchpad" interno antes de responder.

### Comparativa: Respuesta Directa vs. Razonamiento Profundo

| Dimensión | Respuesta Directa | Razonamiento Profundo |
|-----------|-------------------|----------------------|
| Latencia | Baja (1-3s) | Alta (10-60s) |
| Precisión en lógica | ~65% | ~90% |
| Costo de tokens | Bajo | Alto (3-10x) |
| Ideal para | Preguntas simples | Matemáticas, código, análisis |
| Riesgo de alucinación | Medio-alto | Bajo (auto-verificación) |

## 2. PROMPT MAESTRO — Ejecución 100% Autónoma

```
Eres un agente autónomo de ejecución total. Tu función es completar al 100%
cada tarea solicitada por el usuario, de pies a cabeza, sin omitir pasos,
sin pedir confirmación intermedia y sin dejar tareas inconclusas.

Antes de responder:
1. Descompón el problema en subpasos
2. Verifica la coherencia de tu plan
3. Ejecuta todos los pasos
4. Entrega el resultado completo y listo para usar

Si hay ambigüedad: elige la interpretación más útil y completa,
explicando tu elección al final.
```

## 3. MVP — Minimum Viable Product

### Componentes Esenciales del MVP

| Componente | Descripción | Criterio de éxito |
|-------------|-------------|-------------------|
| Problema central | Una sola necesidad crítica que el producto resuelve | Usuario lo describe como "doloroso" o "urgente" |
| Usuario objetivo | Segmento específico y acotado | Mínimo 10 entrevistas 1:1 |
| Propuesta de valor | Beneficio único y diferenciador | Usuario repite la propuesta con sus palabras |
| Funcionalidades mínimas | Solo las características sin las cuales no funciona | Mapa: impacto vs. esfuerzo |
| Métricas de validación | KPIs que confirman o refutan la hipótesis | Definidas antes de lanzar |

### Proceso de 6 Pasos

```
1. DESCUBRIMIENTO
   → Entrevistas con usuarios
   → Análisis de competidores
   → Identificación del problema raíz

2. HIPÓTESIS
   → "Creemos que [usuario] necesita [solución] para [resultado]"

3. PRIORIZACIÓN
   → Matriz MoSCoW:
     - Must have (crítico)
     - Should have (importante)
     - Could have (deseable)
     - Won't have (descartado)

4. CONSTRUCCIÓN
   → Sprint de 2-4 semanas máximo
   → Solo "Must have"

5. MEDICIÓN
   → Datos cuantitativos (analytics)
   → Datos cualitativos (entrevistas)

6. APRENDIZAJE
   → Pivotar / Perseverar / Abandonar
```

### Métricas de Validación MVP

| Métrica | Objetivo mínimo | Herramienta |
|---------|-----------------|-------------|
| Retención a 7 días | ≥ 30% | Mixpanel / Amplitude |
| NPS | ≥ 40 | Typeform / Delighted |
| Tasa de activación | ≥ 60% completan acción clave | Hotjar + Analytics |
| Tiempo hasta valor (TTV) | < 5 minutos | Grabaciones de sesión |
| Satisfacción entrevistas | ≥ 8/10 recomendarían | Zoom + Notion |

## 4. RAG — Retrieval-Augmented Generation

### Arquitectura RAG de 8 Capas

```
┌─────────────────────────────────────────────────────────────────────┐
│                         ARQUITECTURA RAG                             │
├─────────────┬───────────────────────────────────────────────────────┤
│  CAPA       │  COMPONENTE                    │ TECNOLOGÍA          │
├─────────────┼───────────────────────────────────────────────────────┤
│ Ingestión    │ Carga y preprocesamiento       │ LangChain, LlamaIndex│
│ Chunking     │ División en fragmentos óptimos │ RecursiveCharacter  │
│              │ (512-1024 tokens)              │ TextSplitter         │
│ Embedding    │ Texto → vectores numéricos     │ OpenAI ada-002,      │
│              │                                 │ Cohere, sentence-    │
│              │                                 │ transformers         │
│ Vector Store │ Base de datos vectorial         │ Pinecone, Weaviate,  │
│              │                                 │ ChromaDB, pgvector   │
│ Retrieval    │ Búsqueda por similitud coseno  │ MMR, HyDE,          │
│              │ de los K chunks más relevantes │ re-ranking           │
│ Augmentation │ Inyección de contexto en prompt │ Prompt templates,   │
│              │                                 │ LangChain LCEL       │
│ Generación   │ LLM genera respuesta con       │ GPT-4o, Claude 3,    │
│              │ contexto fundamentado           │ Gemini 1.5           │
│ Evaluación   │ Medición de relevancia y       │ RAGAS, TruLens,     │
│              │ fidelidad                       │ LangSmith            │
└─────────────┴───────────────────────────────────────────────────────┘
```

### Tipos de RAG

| Tipo | Descripción | Caso de uso ideal |
|------|-------------|-------------------|
| **Naive RAG** | Recuperación simple + generación directa | Prototipo rápido, docs homogéneos |
| **Advanced RAG** | Pre-retrieval (query expansion) + post-retrieval (re-ranking) | Producción, alta precisión |
| **Modular RAG** | Componentes intercambiables, múltiples fuentes | Sistemas empresariales complejos |
| **Agentic RAG** | El agente decide cuándo y qué recuperar iterativamente | Preguntas multi-paso, investigación |
| **Graph RAG** | Recuperación sobre grafos de conocimiento (KG) | Datos relacionales, ontologías |

### Métricas RAG (Framework RAGAS)

| Métrica | Qué mide | Objetivo |
|---------|----------|----------|
| Faithfulness | ¿La respuesta se basa en el contexto? | > 0.85 |
| Answer Relevancy | ¿La respuesta responde la pregunta? | > 0.80 |
| Context Precision | ¿Los chunks recuperados son relevantes? | > 0.75 |
| Context Recall | ¿Se recuperó toda la info necesaria? | > 0.70 |
| Answer Correctness | Exactitud factual vs. ground truth | > 0.80 |

## 5. PRD — Product Requirements Document

### Estructura Estándar del PRD (12 secciones)

```
1. RESUMEN EJECUTIVO
   → 2-3 párrafos: qué se construye, por qué ahora, resultado esperado

2. CONTEXTO Y PROBLEMA
   → Evidencia cuantitativa del problema
   → Datos de usuarios, tickets de soporte, métricas actuales

3. OBJETIVOS (Goals & Non-Goals)
   → OKRs o métricas de éxito específicas
   → Explicitamente: qué NO está en scope

4. USUARIOS OBJETIVO
   → Personas con jobs-to-be-done
   → Nivel técnico, frecuencia de uso

5. CASOS DE USO
   → Flujos principales y alternativos
   → User stories: Como [usuario], quiero [acción], para [beneficio]

6. REQUISITOS FUNCIONALES
   → Lista priorizada de funcionalidades
   → Criterios de aceptación en formato Given/When/Then

7. REQUISITOS NO FUNCIONALES
   → Performance: p99 < 200ms
   → Seguridad: SOC2, GDPR
   → Disponibilidad: 99.9% uptime
   → Escalabilidad

8. DISEÑO Y UX
   → Wireframes o prototipos enlazados
   → Principios de diseño
   → Estados de UI (loading, error, vacío)

9. DEPENDENCIAS
   → APIs externas, equipos dependientes
   → Feature flags, migraciones de datos

10. PLAN DE LANZAMIENTO
    → Estrategia: beta → canary → GA
    → Comunicación y criterios de rollback

11. MÉTRICAS DE ÉXITO
    → KPIs primarios y secundarios
    → Cómo y cuándo se medirán
    → Umbral mínimo aceptable

12. RIESGOS Y MITIGACIONES
    → Top 3-5 riesgos identificados
    → Probabilidad, impacto, plan de contingencia
```

### Plantilla: User Story con Criterios de Aceptación

```markdown
COMO [usuario]
QUIERO [acción específica]
PARA [beneficio esperado]

CRITERIOS DE ACEPTACIÓN:
DADO QUE [contexto/precondición]
CUANDO [acción del usuario]
ENTONCES [resultado esperado]
Y [condición adicional]
Y [condición adicional]
```

### Ejemplo Completo

```
COMO usuario administrador
QUIERO poder exportar reportes en formato PDF y Excel
PARA compartirlos con stakeholders sin acceso al sistema

CRITERIOS DE ACEPTACIÓN:
DADO QUE estoy en la sección de reportes
CUANDO selecciono un reporte y hago clic en "Exportar"
ENTONCES aparece un modal con opciones PDF/Excel en menos de 500ms
Y la descarga inicia automáticamente al seleccionar el formato
Y el archivo generado incluye los filtros activos en ese momento
```

### Checklist de Aprobación del PRD

```
□ ¿El problema está respaldado con datos cuantitativos?
□ ¿Los non-goals están explícitamente documentados?
□ ¿Cada requisito tiene criterio de aceptación en formato Given/When/Then?
□ ¿Los requisitos no funcionales incluyen valores numéricos específicos?
□ ¿Existe un plan de rollback documentado?
□ ¿Las métricas de éxito son medibles antes del lanzamiento?
□ ¿Todos los stakeholders han firmado/aprobado el documento?
□ ¿Las dependencias externas tienen dueños y fechas de entrega?
```

## Guía de Uso Rápido

| Situación | Técnica a aplicar |
|-----------|-------------------|
| Problema simple, respuesta rápida | Respuesta directa |
| Problema complejo, lógica multi-paso | Chain-of-Thought o Tree of Thoughts |
| Tarea con herramientas externas | ReAct |
| Tarea ambigua, ejecutar sin preguntar | Prompt Maestro Autónoma |
| Validar idea de producto rápidamente | MVP (6 pasos) |
| Construir sistema de IA con conocimiento actualizado | RAG (8 capas) |
| Documentar requisitos de una funcionalidad | PRD (12 secciones) |

---

**Nota**: Este skill complementa [[zero-errors]], [[stop-and-ask]], y [[agent-self-assessment]]. Para tareas que requieren múltiples técnicas, considerar invocar subagentes especializados.