---
schema: 1
figura: 01-cap08-dependencias-atc.svg
tipo: diagrama-conceptual
estado: borrador
fecha: '2026-12-24'
herramienta:
  nombre: matplotlib
  version: 3.10.9
fuentes:
  - referencia: "AIP España, GEN 3.3 (recursos/fuentes/aip/aip-espana-GEN_3_3_es.pdf)"
    licencia: "cita y referencia"
restricciones:
  - el ACC es un centro de control, no un aeropuerto
  - la torre controla el aeródromo y el circuito
  - sin logotipos ni libreas de aerolíneas reales
revision:
  persona: ''
  fecha: ''
master_editable: tools/figuras/01_derecho_aereo.py
---

# 01-cap08-dependencias-atc

**Qué enseña.** Las tres dependencias del servicio de control y la fase de vuelo de cada una. Texto
en `cap08-servicio-de-transito-aereo.qmd`, «Servicio de control (ATC)».

**Estado.** Redibujada el 24 de diciembre de 2026 en SVG, en ES y EN. El avión del circuito vuela en
el sentido de las flechas. Se añaden «Salida» y «Llegada». Sigue en `borrador`: falta la revisión
técnica final.

## Procedencia actual

Dibujada con matplotlib 3.10.9 por `dependencias_atc()`, en `tools/figuras/01_derecho_aereo.py`, que
es el máster de las dos ediciones. Se regenera con:

```bash
python3 tools/figuras/01_derecho_aereo.py [--lang en] 01-cap08-dependencias-atc
```

Sigue el «Estilo pictográfico (libro 01)» de `GUIA_ILUSTRACIONES.md`. El modelo visual es una
propuesta de Ramón hecha con Gemini en diciembre de 2026: sirvió de referencia de estilo y no se ha
copiado ningún trazo. SVG insertado con `width="100%"`.

## Procedencia de la versión anterior

Generada con ChatGPT (chatgpt.com) el 20-11-2026 con el prompt de esta ficha y la figura anterior adjunta, sin retoques posteriores.
La edición inglesa es la española aceptada, editada en la misma herramienta para sustituir
sólo los rótulos por los de «Edición inglesa». La figura anterior no tenía la procedencia
documentada.

## Qué fallaba en la figura anterior

* Dibuja el ACC como una terminal de aeropuerto con torre. Es un centro de control, en un edificio
  propio, lejos de los aeropuertos.
* Rotula la torre «TWR - Suelo» y «gestión de pista y rodaje». La torre controla el aeródromo y el
  circuito: despegues, aterrizajes, rodaje y el tránsito del circuito.

## Prompt de la versión anterior

```text
Genera una ilustración didáctica para un manual teórico de piloto de planeador SPL, a partir de la imagen adjunta.

Tipo de figura: diagrama conceptual en tres bandas horizontales apiladas.
Objetivo didáctico: qué dependencia de control atiende cada fase del vuelo.
Composición: conserva las tres bandas de la imagen adjunta, con estos cambios.
Banda superior, ACC: a la izquierda, un edificio de oficinas bajo y sin torre, con una antena de radar al lado y una sala de pantallas sugerida por la ventana; ningún avión ni pista junto a él. A la derecha, dos aviones en crucero a gran altura unidos al edificio por líneas finas discontinuas de comunicación.
Banda central, APP: un avión que asciende y otro que desciende alrededor de un aeropuerto lejano.
Banda inferior, TWR: la torre junto a la pista. Alrededor de la pista, el rectángulo del circuito de tránsito dibujado con trazo continuo y flechas en sentido antihorario, con un avión en él; otro despegando y otro rodando. La torre se une con líneas finas a los tres.
Etiquetas visibles exactas: «Centro de control de área (ACC): vuelos en ruta», «Control de aproximación (APP): entradas y salidas de la zona del aeropuerto», «Torre (TWR): aeródromo y circuito (despegues, aterrizajes y rodaje)», «Circuito de tránsito».

Estilo: ilustración técnica vectorial plana sobre fondo blanco puro #FFFFFF. Líneas
limpias y uniformes; estructura y líneas guía en azul navy #003366; etiquetas en gris
oscuro #333333, con tipografía sans-serif legible. Sin sombras realistas, degradados
decorativos, texturas, efectos 3D, fondos fotográficos, marcas de agua, logotipos ni
texto ornamental. La trayectoria por el aire es continua.

Restricciones: todo el texto debe estar en español y ser breve. No inventes cifras,
escalas, símbolos aeronáuticos, procedimientos, logotipos ni detalles técnicos. Aviones
genéricos, sin librea de ninguna aerolínea. No incluyas texto de placeholder, palabras
como MOCKUP o ToDo, ni referencias a archivos. Entrega una composición vertical, con
espacio suficiente para que las etiquetas se lean a 9 pt al imprimirse.
```

## Edición inglesa

«Area control centre (ACC): en-route flights», «Approach control (APP): arrivals and departures
around the airport», «Aerodrome control tower (TWR): aerodrome and circuit (take-offs, landings and
taxiing)», «Traffic circuit». Términos de `en/terminologia.yml`.


## Sustitución del 2026-12-15

Imagen importada en el taller; pendiente de revisión técnica. Herramienta anterior: ChatGPT (chatgpt.com).
