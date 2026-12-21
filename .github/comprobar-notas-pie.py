#!/usr/bin/env python3
"""Avisa de las notas al pie que el PDF imprime antes que su llamada.

Typst 0.15 puede dejar la nota al pie de una página y su llamada en la
siguiente (typst/typst#5314): al colocar la nota, la página encoge, una línea
pasa a la siguiente y el control de huérfanas arrastra la que lleva la
llamada, pero la nota ya está compuesta. Le pasaba a todo callout con notas
que saltara de página, por el `#block[]` con que Quarto los envuelve; eso lo
corrige `_extensions/orange-book-es/callout-notas.lua` (issue #98). En párrafos
y listas sigue pudiendo ocurrir, y no se ve sin hojear el PDF.

Se pregunta al propio Typst: se compila el `index.typ` que deja Quarto con
una consulta añadida que compara la página de cada nota con la de su llamada.
Hace falta haber compilado antes los PDF (`make`).

Una nota que *continúa* en la página siguiente a su llamada es composición
normal y no se cuenta. Una nota *anterior* a su llamada es el fallo, y de
momento es un aviso, no un error: no hay arreglo en la maqueta que no cueste
la protección de huérfanas en toda la colección.
"""
import glob
import json
import os
import shutil
import subprocess
import sys

CONSULTA = """

// El texto de la nota, sin la estructura: con repr(), una nota que enlaza
// su cita se enseñaba como «sequence(link(dest: …».
#let plano(c) = {
  if type(c) == str { c }
  else if c.has("text") { c.text }
  else if c.has("children") { c.children.map(plano).sum(default: "") }
  else if c.has("body") { plano(c.body) }
  else if c.func() == [ ].func() { " " }
  else { "" }
}

#context {
  let malas = query(footnote.entry).filter(e => e.location().page() < e.note.location().page())
  [#metadata(malas.map(e => {
    let t = plano(e.note.body).clusters()
    (
      llamada: e.note.location().page(),
      nota: e.location().page(),
      texto: t.slice(0, calc.min(70, t.len())).join(default: ""),
    )
  })) <comprobar-notas-pie>]
}
"""


def typst():
    return os.environ.get("QUARTO_TYPST") or shutil.which("typst") or "typst"


def fuentes_quarto():
    salida = subprocess.run(["quarto", "--paths"], capture_output=True, text=True, check=True)
    return os.path.join(salida.stdout.strip().splitlines()[-1], "formats", "typst", "fonts")


def comprobar(libro, fuentes):
    index = os.path.join(libro, "index.typ")
    temporal = os.path.join(libro, ".comprobar-notas-pie.typ")
    with open(index, encoding="utf-8") as f:
        fuente = f.read()
    with open(temporal, "w", encoding="utf-8") as f:
        f.write(fuente + CONSULTA)
    try:
        r = subprocess.run(
            [typst(), "eval", "query(<comprobar-notas-pie>).map(it => it.value)",
             "--in", temporal,
             "--package-path", os.path.join(libro, ".quarto", "typst", "packages"),
             "--font-path", fuentes],
            capture_output=True, text=True,
        )
    finally:
        os.remove(temporal)
    if r.returncode != 0:
        print(f"::error::{libro}: Typst no pudo evaluar la consulta:\n{r.stderr.strip()}")
        return None
    return json.loads(r.stdout)[0]


def main():
    libros = sys.argv[1:] or sorted(glob.glob("0*-*") + glob.glob("en/0*-*"))
    libros = [l.rstrip("/") for l in libros if os.path.isfile(os.path.join(l, "index.typ"))]
    if not libros:
        print("::error::No hay ningún index.typ: compila antes los PDF con make")
        return 1
    fuentes = fuentes_quarto()
    errores = 0
    avisos = 0
    for libro in libros:
        malas = comprobar(libro, fuentes)
        if malas is None:
            errores += 1
            continue
        for m in malas:
            avisos += 1
            print(f"::warning::{libro}: nota al pie en la p. {m['nota']} y su llamada en la "
                  f"p. {m['llamada']}: {m['texto']}")
    print(f"Revisados {len(libros)} libros; {avisos} notas antes de su llamada.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
