-- Filtro Pandoc: convierte un .qmd de la colección en Markdown pensado para
-- que lo indexe un RAG (NotebookLM y similares), no para que lo lea un humano.
--
-- Un RAG no ve la maqueta: trocea el texto y recupera trozos sueltos. Todo lo
-- que aquí se traduce persigue que cada trozo se explique solo:
--
--   * Los recuadros pierden el div y ganan su etiqueta COMO TEXTO. Sin esto,
--     pandoc emite `<div class="callout-warning" title="Seguridad">` y el dato
--     que importa —que eso es una advertencia de seguridad— queda en un
--     atributo HTML que el chunk arrastra como basura.
--   * Las ilustraciones no viajan al RAG, pero su pie sí dice algo. La imagen
--     se sustituye por el pie, marcado como tal.
--   * Las referencias cruzadas se resuelven a "figura 5.1". El .qmd las escribe
--     `@fig-04-cap05-pistola-luces`, que como texto no informa de nada.
--
-- Recibe por metadatos:
--   etiqueta  "5" para el capítulo 5, "A" para el apéndice A, "" si no numera.
--
-- Los encabezados bajan un nivel: en el fichero de salida el H1 es el título
-- del libro, así que el capítulo pasa a H2 y sus secciones a H3.

local etiqueta = ""
local numeros = {}          -- id de figura/tabla -> "5.1"
local nfig, ntbl = 0, 0
local sec = { 0, 0, 0, 0, 0 }

-- Etiqueta de cada recuadro cuando el .qmd no la trae en title=. Es el mismo
-- mapeo del temario que usa la maqueta (warning → Seguridad, etc.); en la
-- práctica todos los bloques traen su title=, pero sin este respaldo un bloque
-- sin título perdería la categoría en silencio.
--
-- Los textos que el filtro escribe van por idioma: construir.sh pasa
-- `idioma` (es/en) según el `lang:` del _quarto.yml del libro.
local TEXTOS = {
  es = {
    etiquetas = {
      ["callout-warning"]   = "Seguridad",
      ["callout-important"] = "Normativa",
      ["callout-tip"]       = "Regla de oro",
      ["callout-note"]      = "Airmanship",
    },
    resumen = "Resumen del capítulo", ejercicio = "Ejercicio",
    Figura = "Figura", Tabla = "Tabla", figura = "figura", tabla = "tabla",
  },
  en = {
    etiquetas = {
      ["callout-warning"]   = "Safety",
      ["callout-important"] = "Regulation",
      ["callout-tip"]       = "Golden rule",
      ["callout-note"]      = "Airmanship",
    },
    resumen = "Chapter summary", ejercicio = "Exercise",
    Figura = "Figure", Tabla = "Table", figura = "figure", tabla = "table",
  },
}
local T = TEXTOS.es
local ETIQUETAS = T.etiquetas

local function numero(n)
  if etiqueta == "" then return tostring(n) end
  return etiqueta .. "." .. n
end

-- Pandoc no interpreta el {#tbl-x} del pie de tabla: lo deja literal en el
-- texto (comprobado). Hay que sacarlo a mano, y quitarlo del pie visible.
local function id_de_pie(inlines)
  for _, il in ipairs(inlines) do
    if il.t == "Str" then
      local id = il.text:match("^{#(tbl%-[%w%-]+)}$")
      if id then return id end
    end
  end
  return nil
end

local function limpia_pie(inlines)
  local salida = pandoc.List({})
  for _, il in ipairs(inlines) do
    if il.t == "Str" and il.text:match("^{#tbl%-[%w%-]+}$") then
      -- Se va también el espacio que lo separaba del pie.
      if #salida > 0 and salida[#salida].t == "Space" then salida:remove(#salida) end
    else
      salida:insert(il)
    end
  end
  return salida
end

-- --- PRIMERA PASADA: numerar ---------------------------------------------
-- Va aparte porque una referencia puede ir ANTES que la figura a la que
-- apunta (pasa ya en cap05 de Comunicaciones), y entonces al resolverla el
-- número aún no existiría.
-- Se numeran TODAS las figuras y tablas, tengan id o no: si sólo se contaran
-- las referenciadas, en un capítulo con una tabla con id y otra sin él saldría
-- "Tabla 1.1" seguida de "Tabla", que al lector del RAG le parecería un fallo.
local function numerar(doc)
  doc:walk({
    Figure = function(f)
      nfig = nfig + 1
      if f.identifier ~= "" then numeros[f.identifier] = numero(nfig) end
    end,
    Table = function(t)
      if #t.caption.long == 0 then return end
      ntbl = ntbl + 1
      local id = t.identifier ~= "" and t.identifier or id_de_pie(t.caption.long[1].content or {})
      if id then numeros[id] = numero(ntbl) end
    end,
  })
end

-- --- SEGUNDA PASADA: transformar -----------------------------------------

local function Header(h)
  h.level = h.level + 1
  if etiqueta ~= "" and not h.classes:includes("unnumbered") then
    if h.level == 2 then
      h.content = { pandoc.Str(etiqueta .. "."), pandoc.Space(), table.unpack(h.content) }
    else
      local prof = h.level - 2
      sec[prof] = sec[prof] + 1
      for i = prof + 1, #sec do sec[i] = 0 end
      local partes = { etiqueta }
      for i = 1, prof do partes[#partes + 1] = tostring(sec[i]) end
      h.content = { pandoc.Str(table.concat(partes, ".")), pandoc.Space(), table.unpack(h.content) }
    end
  end
  return h
end

-- Asciende a encabezado propio un bloque cuya primera línea ya es su título en
-- negrita, y devuelve el resto del contenido debajo.
--
-- Lo usan el post-it y el ejercicio, que son los dos bloques que un RAG debe
-- recuperar enteros: el resumen es lo más denso del capítulo y el ejercicio no
-- se entiende partido por la mitad. Como encabezado, el troceador los trata como
-- unidad en vez de dejarlos colgando del apartado anterior.
--
-- Si la primera línea no es un título en negrita se antepone `respaldo`, para
-- que el bloque nunca se quede sin rótulo; si lo es, se asciende ésa en vez de
-- añadir otra y dejar el título dos veces seguidas.
local function con_titulo(d, respaldo)
  local contenido = pandoc.List(d.content)
  local titulo = pandoc.List({ pandoc.Str(respaldo) })
  local primero = contenido[1]
  if primero and primero.t == "Para" and #primero.content == 1
      and primero.content[1].t == "Strong" then
    titulo = pandoc.List(primero.content[1].content)
    contenido:remove(1)
  end
  local bloques = pandoc.List({ pandoc.Header(3, titulo, { class = "unnumbered" }) })
  bloques:extend(contenido)
  return bloques
end

local function Div(d)
  -- Recuadro del temario: se convierte en cita con su etiqueta por delante.
  for clase, respaldo in pairs(ETIQUETAS) do
    if d.classes:includes(clase) then
      local titulo = d.attributes.title or respaldo
      local bloques = pandoc.List({ pandoc.Para({ pandoc.Strong({ pandoc.Str(titulo) }) }) })
      bloques:extend(d.content)
      return pandoc.BlockQuote(bloques)
    end
  end

  -- El resumen de cada capítulo. Pasa a ser un encabezado propio: es el trozo
  -- más denso del capítulo y así el troceador lo recupera como unidad. Los 76
  -- postits de la colección abren con su propio título en negrita
  -- ("**Resumen del capítulo: definiciones y técnica**").
  if d.classes:includes("postit") then
    return con_titulo(d, T.resumen)
  end

  -- Ejercicio resuelto: mismo trato. Enunciado, procedimiento y solución sólo
  -- valen juntos, y su primera línea ya es el rótulo
  -- ("**Ejercicio 4.1 — Cadena de rumbos con viento.**").
  if d.classes:includes("ejercicio") then
    return con_titulo(d, T.ejercicio)
  end

  -- "Más allá del examen": el contenido se queda (es materia), pero el div
  -- sobra. La entradilla ↗ MÁS ALLÁ DEL EXAMEN ya va dentro, como texto.
  if d.classes:includes("mas-alla") then
    return d.content
  end

  -- Los arcos del anemómetro (cap06 del libro 8): el color es maqueta y el RAG
  -- no lo ve; el texto ya abre diciendo qué arco es. El div se desenvuelve.
  for _, arco in ipairs({ "arco-blanco", "arco-verde", "arco-amarillo", "arco-rojo" }) do
    if d.classes:includes(arco) then
      return d.content
    end
  end

  return d
end

local function Span(s)
  if s.classes:includes("mas-alla-tag") then return s.content end
  -- El círculo coloreado de las señales de luces (luz-verde/luz-roja) pierde el
  -- color aquí —el RAG no lo vería— pero el glifo se queda. Sin desenvolverlo,
  -- gfm lo escribiría como <span class="..."> y el trozo arrastraría basura.
  if s.classes:includes("luz-verde") or s.classes:includes("luz-roja") then
    return s.content
  end
  return s
end

-- gfm escribe Math inline como $`TeX`$, que para un RAG es ruido. Convertimos
-- sólo las construcciones que usa la colección a texto plano legible.
local function Math(m)
  local t = m.text
  -- Subíndices. La regla exigía una letra justo antes del `_`, y se colaba
  -- `(L/D)_{efectiva}`, cuyo carácter previo es un paréntesis: el CI lo cazó
  -- como TeX crudo. Cualquier cosa puede llevar subíndice, así que no se pide
  -- nada delante.
  t = t:gsub("_%{([^}]+)%}", "_%1")
  -- Los envoltorios de estilo se desenvuelven: al RAG le llega texto plano y la
  -- negrita o la redonda de una fórmula no le dicen nada. `\mathbf` se coló 23
  -- veces sin que nadie protestara, porque no estaba en la lista de TeX crudo
  -- que vigila el CI. Ahora sí está.
  t = t:gsub("\\mathrm%s*%{([^}]+)%}", "%1")
  t = t:gsub("\\mathbf%s*%{([^}]+)%}", "%1")
  t = t:gsub("\\mathit%s*%{([^}]+)%}", "%1")
  t = t:gsub("\\text%s*%{([^}]+)%}", "%1")
  t = t:gsub("\\sqrt%s*%{([^}]+)%}", "√%1")
  t = t:gsub("%^{\\circ}", "°")
  t = t:gsub("%^\\circ", "°")
  t = t:gsub("%{,%}", ",")
  -- El libro 5 escribe la sustentación con `\tfrac{1}{2}`; el medio se deja en
  -- su signo y las demás variantes de fracción se tratan como `\frac`.
  t = t:gsub("\\tfrac%s*%{1%}%s*%{2%}", "½")
  t = t:gsub("\\[td]frac", "\\frac")
  t = t:gsub("\\frac%s*%{([^{}]+)%}%s*%{([^{}]+)%}", "(%1) / %2")
  t = t:gsub("\\times", "×")
  t = t:gsub("\\cdot", "·")
  t = t:gsub("\\pm", "±")
  -- Los ejercicios resueltos del libro 9 traen aproximaciones y desigualdades
  -- que ningún otro capítulo usaba. Sin traducirlas, el CI aborta: hay un
  -- guardián que falla ante cualquier TeX crudo en el Markdown para RAG.
  t = t:gsub("\\approx", "≈")
  t = t:gsub("\\div", "÷")
  t = t:gsub("\\leq", "≤")
  t = t:gsub("\\le%f[%A]", "≤")
  t = t:gsub("\\geq", "≥")
  t = t:gsub("\\ge%f[%A]", "≥")
  t = t:gsub("\\rightarrow", "→")
  t = t:gsub("\\to%f[%A]", "→")
  t = t:gsub("\\%%", "%%")
  t = t:gsub("\\alpha", "α")
  t = t:gsub("\\gamma", "γ")
  t = t:gsub("\\varphi", "φ")
  t = t:gsub("\\phi", "φ")
  t = t:gsub("\\rho", "ρ")
  -- \qquad antes que \quad: si no, el primero se quedaría a medio traducir.
  t = t:gsub("\\qquad", ";")
  t = t:gsub("\\quad", " ")
  -- Las funciones llevan espacio a los lados: `W\cos\gamma` debe quedar
  -- «W cos γ», no «Wcos\gamma».
  t = t:gsub("\\sin", " sin ")
  t = t:gsub("\\cos", " cos ")
  t = t:gsub("\\tan", " tan ")
  t = t:gsub("sinα", "sin α")
  t = t:gsub("cosα", "cos α")
  t = t:gsub("\\ ", " ")
  t = t:gsub("\\,", " ")
  t = t:gsub("%s+", " ")
  t = t:gsub("^ ", ""):gsub(" $", "")
  return pandoc.Str(t)
end

-- La imagen no llega al RAG; su pie sí informa. Los contadores de esta pasada
-- son otros, pero recorren el árbol en el mismo orden que los de `numerar()`,
-- así que dan los mismos números.
local vfig, vtbl = 0, 0

local function Figure(f)
  vfig = vfig + 1
  local pie = pandoc.utils.stringify(f.caption.long)
  local texto = T.Figura .. " " .. numero(vfig)
  if pie ~= "" then texto = texto .. ": " .. pie end
  return pandoc.Para({ pandoc.Emph({ pandoc.Str(texto) }) })
end

-- gfm no tiene sintaxis de pie de tabla: si se deja en el Table, el pie se
-- pierde al escribir. Se saca a un párrafo propio delante de la tabla.
local function Table(t)
  local pies = t.caption.long
  if #pies == 0 then return t end
  vtbl = vtbl + 1
  local inlines = pies[1].content or {}
  local limpio = limpia_pie(inlines)
  local cabeza = pandoc.List({ pandoc.Str(T.Tabla .. " " .. numero(vtbl) .. ":"), pandoc.Space() })
  cabeza:extend(limpio)
  t.caption.long = pandoc.Blocks({})
  return { pandoc.Para({ pandoc.Strong(cabeza) }), t }
end

-- @fig-x / @tbl-x -> "figura 5.1". Pandoc los lee como citas bibliográficas.
local function Cite(c)
  local id = c.citations[1] and c.citations[1].id
  if not id then return c end
  local clase = id:match("^fig%-") and T.figura or (id:match("^tbl%-") and T.tabla)
  if not clase then return c end
  local n = numeros[id]
  if not n then
    -- Referencia a algo que no está en este fichero. Mejor la palabra sola
    -- que un identificador que no dice nada.
    return pandoc.Str(clase)
  end
  return pandoc.Str(clase .. " " .. n)
end

function Pandoc(doc)
  etiqueta = pandoc.utils.stringify(doc.meta.etiqueta or "")
  T = TEXTOS[pandoc.utils.stringify(doc.meta.idioma or "es")] or TEXTOS.es
  ETIQUETAS = T.etiquetas
  numerar(doc)
  return doc:walk({
    Header = Header,
    Div = Div,
    Span = Span,
    Math = Math,
    Figure = Figure,
    Table = Table,
    Cite = Cite,
  })
end
