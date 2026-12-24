# Taller de ilustraciones SPL

Herramienta personal para revisar las imágenes de los nueve libros en español. Lee
los capítulos, las imágenes y sus fichas directamente del repositorio Quarto.

## Abrir el taller

Requiere Python 3, PyYAML y Pillow. Con esas dependencias instaladas, ejecuta desde
la raíz del repositorio:

```bash
python3 tools/ilustraciones/servidor.py
```

Si no están instaladas, puedes arrancarlo con `uv run --with pyyaml --with pillow python tools/ilustraciones/servidor.py`.
Abre <http://127.0.0.1:8765/> en el perfil donde ya usas ChatGPT.

### Conectar ese perfil a ChatGPT

Una sola vez, abre `chrome://extensions` en Chrome o `brave://extensions` en Brave.
Activa **Modo de desarrollador**, pulsa **Cargar descomprimida** y elige
`tools/ilustraciones/extension`. Recarga el taller: arriba a la derecha debe decir
**Navegador conectado**. La extensión actúa en una pestaña nueva de `chatgpt.com`
con la sesión de ese perfil; no necesita una clave API.

En una ficha, elige **Corregir adjuntando el original**, **Recrear desde cero** o un
prompt guardado y pulsa **Generar en ChatGPT**. La imagen que devuelve la pestaña
aparece en el comparador. Si el taller te pide pulsar **Enviar** en ChatGPT, deja
abierta esa pestaña: la extensión seguirá pendiente del resultado y lo devolverá
al comparador. También puedes importar un archivo o copiar la imagen y pulsar
**Pegar desde el portapapeles**. El atajo Ctrl+V o ⌘+V funciona desde la ficha
cuando el foco está fuera de un campo de texto.
Para gráficos cuantitativos, documentos y fotografías, consulta el máster o la fuente
original en la ficha.

Las figuras SVG se dibujan por código (`tools/figuras/`). El taller las muestra y deja
editar su pie y su texto alternativo, pero no sustituir la imagen: se cambia el script y
se regenera.

## Qué se guarda

- Los pies y textos alternativos se editan en cada aparición de la figura. Las
  cubiertas y recursos sin uso admiten un pie propio de la galería en `prompts/`.
- Después de comparar, **Guardar cambios** sustituye el archivo en su formato de
  destino, conserva los identificadores de Quarto y anota el cambio de contenido en
  el `CHANGELOG`. La marca «EN REVISIÓN» se conserva salvo que marques su retirada.
- Los originales se copian a `$XDG_STATE_HOME/taller-spl/copias/` (por defecto,
  `~/.local/state/taller-spl/copias/`). La ficha muestra la carpeta concreta después
  de guardar. Si el archivo se usa en varios capítulos, el cambio de imagen afecta
  a todos ellos; sus pies se editan independientemente.
- La sustitución no compila ni publica el libro. Para revisar el resultado, compila
  los entregables afectados y actualiza `make espejo` y su índice tras editar los
  `.qmd`.

Pruebas de edición, sustitución y recuperación:

```bash
python3 -m unittest discover -s tools/ilustraciones
```
