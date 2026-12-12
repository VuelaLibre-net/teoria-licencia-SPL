---
schema: 1
figura: 04-cap06-estructura-emergencia.jpg
tipo: diagrama-operativo
estado: marcado-corregir
fecha: "2026-12-12"
herramienta:
  nombre: "ilustración vectorial"
  version: ""
fuentes:
  - referencia: "SERA.14095(b)(1)(ii) y (c)(1)(ii); cap06:39-52"
    licencia: "documentación oficial / contenido propio del manual"
hallazgo: "TEC-05, NOR-11"
revision:
  persona: ""
  fecha: ""
master_editable: ""
---

# 04-cap06-estructura-emergencia

**Qué enseña.** Secuencia oficial preferente de una llamada de socorro (MAYDAY ×3) o urgencia (PAN PAN ×3) conforme a `SERA.14095(b)(1)(ii)` (`cap06`).

**Estado.** Marcada con `.corregir` en ES y EN (fase 3, #83). Pendiente de rehacer en Lote 2 (prioritaria dentro de `TEC-05`).

## Qué falla en la figura original

* Usa anglicismos (`e.g.` tres veces) y la palabra inventada `Llamativo` en lugar de *Indicativo*.
* Invierte el orden oficial SERA (pone posición antes que naturaleza e intenciones), omite `Personas a bordo (POB)` y dibuja flechas de retorno sin sentido.

## Prompt / Especificación

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL.

Tipo de figura: diagrama de flujo secuencial en bloques limpios.
Composición: cabecera con «MAYDAY ×3 (Socorro) / PAN PAN ×3 (Urgencia)» seguida de 6 bloques numerados en orden lineal descendente (sin flechas de retorno) según `SERA.14095(b)(1)(ii)`: 1. **A QUIÉN** (Dependencia ATS, p. ej. Madrid Información); 2. **QUIÉN** (Identificación y tipo, p. ej. Velero ASK-21 EC-DPE); 3. **QUÉ PASA** (Naturaleza del peligro o urgencia); 4. **INTENCIONES** (Acción prevista y ayuda solicitada); 5. **DÓNDE** (Posición, altitud/FL y rumbo); 6. **PERSONAS Y OTROS DATOS** (Personas a bordo — POB — y datos útiles). Español limpio, sin `e.g.` ni «Llamativo».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura, ejes y líneas guía en azul navy #003366; etiquetas
en gris oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas,
degradados decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua,
logotipos ni texto ornamental.

Restricciones: todo el texto debe estar en español y ser breve. Los miles se separan
con punto y los decimales con coma. No inventes cifras, escalas, símbolos aeronáuticos,
procedimientos, logotipos ni detalles técnicos. No incluyas texto de placeholder,
palabras como MOCKUP o ToDo, ni referencias a archivos. Deja espacio suficiente para
que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

«MAYDAY ×3 (Distress) / PAN PAN ×3 (Urgency)», «1. WHOM (ATS unit)», «2. WHO (Callsign & type)», «3. WHAT (Nature of condition)», «4. INTENTIONS (Pilot intentions & help)», «5. WHERE (Position, altitude/FL, heading)», «6. POB & OTHER (Persons on board & useful data)».
