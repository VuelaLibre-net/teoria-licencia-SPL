-- Quita el `#block[]` con que Quarto envuelve cada `#callout(...)` en Typst.
--
-- Quarto (filters/modules/typst.lua, typst_function_call) mete la llamada en un
-- pandoc.Div, que el escritor de typst emite como `#block[ #callout(...) ]`. Y
-- Typst 0.15 coloca mal las notas al pie de un bloque no partible anidado en
-- otro: si el recuadro no cabe y salta entero a la página siguiente, sus notas
-- se quedan al pie de la anterior, lejos de sus llamadas (issue #98; en Typst,
-- typst/typst#5314). El mismo recuadro sin el envoltorio las lleva consigo.
--
-- Quarto justifica el envoltorio por los callouts con referencia cruzada, cuyo
-- show rule desmonta `it.body.children`. Ésos van dentro de un #figure y su
-- Div lleva identificador; la colección no tiene ninguno, y el filtro sólo
-- quita el Div pelado.
--
-- Va en `post-render` y no junto a postit.lua (`post-quarto`) porque en esa
-- fase los callouts todavía son nodos de Quarto: la llamada `#callout(` y su
-- Div aparecen al renderizarlos.

local function es_envoltorio_de_callout(el)
  if el.identifier ~= "" or #el.classes > 0 or #el.content == 0 then
    return false
  end
  local primero = el.content[1]
  if (primero.t ~= "Plain" and primero.t ~= "Para") or #primero.content == 0 then
    return false
  end
  local raw = primero.content[1]
  return raw.t == "RawInline" and raw.format == "typst"
    and raw.text:sub(1, #"#callout(") == "#callout("
end

return {
  Div = function(el)
    if es_envoltorio_de_callout(el) then
      return el.content
    end
    return nil
  end,
}
