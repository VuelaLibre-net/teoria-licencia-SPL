// Presentación del glosario al estilo de glossarium
// (https://typst.app/universe/package/glossarium): término en negrita, raya y
// definición seguida, en sangría francesa y con las entradas sin partir entre
// páginas.
//
// No se usa el paquete en sí, a propósito: exige declarar las entradas como
// diccionarios de Typst, lo que sacaría el glosario de los .qmd —que son la
// fuente canónica— y del EPUB. Además su función principal (referenciar
// términos con @clave y generar retroenlaces) no tendría aquí nada que hacer:
// el contenido no lleva ni una sola referencia al glosario. Esto reproduce su
// aspecto sobre la lista de definición nativa, que sí sale en PDF y en EPUB.
//
// Alcance: esta regla es GLOBAL y alcanza a cualquier lista de definición del
// libro, no sólo al glosario. Los ': ' de los capítulos son pies de tabla de
// Quarto: comparten sintaxis pero no generan `terms`, así que no le afectan.
//
// La excepción son los créditos de los reconocimientos, que también son una
// lista de términos y no deben salir con este aspecto. `creditos()`, en
// preliminares.typ, redefine `terms.item` dentro de su bloque y sobrescribe
// esta regla sólo ahí. Si se añade otra lista de definición fuera del glosario,
// hereda esto salvo que haga lo mismo.
//
// No se colorea el término: brand-color se define después de este include, así
// que no es legible desde aquí, y la negrita es además el estilo por defecto de
// glossarium. Si algún día se añade un _brand.yml, esto no desentonará.

// Pandoc envuelve cada definición en un #block, que forzaría un salto de línea
// tras el término. Se desenvuelve para que quede seguida, como en glossarium.
#let _glosario-descripcion(d) = {
  if d.func() == block and d.has("body") { d.body } else { d }
}

// El hueco entre entradas debe superar claramente al interlineado (hoy 0.75em)
// o el ojo no distingue dónde acaba una definición y empieza la siguiente. Se
// usa el mismo valor que las listas del cuerpo, por coherencia: si se toca el
// leading en lib.typ, hay que revisar este número.
//
// Sangría francesa, como glossarium: el término arranca en el margen y las
// líneas siguientes de la entrada se sangran, para que los términos se lean de
// un vistazo en la columna izquierda. Tiene que ser un `par(...)` explícito: un
// `set par(hanging-indent: ...)` dentro del bloque no surte efecto, porque el
// contenido en línea de un block no llega a formar párrafo.
#show terms.item: it => block(breakable: false, below: 1.2em, width: 100%)[
  #par(hanging-indent: 1.8em)[#text(weight: "bold")[#it.term]#h(0.35em)#sym.dash.em#h(0.35em)#_glosario-descripcion(it.description)]
]
