"use strict";

const $ = (id) => document.getElementById(id);
const canal = "taller-spl";
const dialogo = $("ficha");
const trabajos = new Map();
const formatosImagen = new Map([["image/png", "png"], ["image/jpeg", "jpg"], ["image/webp", "webp"]]);
let libro;
let inventario = [];
let detalle;
let propuesta;
let token;
let conectada = false;
let seleccion = 0;
let apertura = 0;
let editado = false;
let guardando = false;
let borradores = new Map();

function nodo(etiqueta, texto, clase) {
  const elemento = document.createElement(etiqueta);
  if (texto !== undefined) elemento.textContent = texto;
  if (clase) elemento.className = clase;
  return elemento;
}

function mensaje(id, texto, error = false) {
  $(id).textContent = texto;
  $(id).toggleAttribute("data-error", error);
}

function url(ruta, idLibro, imagen, extra = {}) {
  const consulta = new URLSearchParams({ libro: idLibro, ...extra });
  if (imagen) consulta.set("imagen", imagen);
  return `${ruta}?${consulta}`;
}

async function api(ruta, opciones) {
  const respuesta = await fetch(ruta, opciones);
  const datos = await respuesta.json();
  if (!respuesta.ok) throw new Error(datos.error || "No se pudo completar la petición.");
  return datos;
}

function normalizar(texto) {
  return texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
}

function capitulo(nombre) {
  const m = nombre.match(/^cap(\d+)-/);
  return m ? `Cap. ${m[1]}` : nombre.replace(/\.qmd$/, "").replaceAll("-", " ");
}

function pintarGaleria() {
  const termino = normalizar($("buscar").value.trim());
  const pagina = $("capitulo").value;
  const filtro = $("filtro").value;
  const visibles = inventario.filter((imagen) => {
    const coincide = !termino || normalizar(`${imagen.titulo} ${imagen.nombre} ${imagen.capitulos.join(" ")}`).includes(termino);
    if (!coincide || (pagina && !imagen.capitulos.includes(pagina))) return false;
    return {
      todas: true,
      revision: imagen.revision,
      tecnica: imagen.estado === "revision-tecnica",
      cubiertas: imagen.tipo === "Cubierta",
      "sin-uso": imagen.tipo === "Sin uso",
    }[filtro];
  });
  const revisiones = inventario.filter((imagen) => imagen.revision).length;
  $("recuento").textContent = `${visibles.length} de ${inventario.length} imágenes · ${revisiones} marcadas en el libro`;
  $("galeria").replaceChildren(...visibles.map((imagen) => {
    const tarjeta = nodo("button", undefined, "tarjeta");
    tarjeta.type = "button";
    tarjeta.title = imagen.nombre;
    tarjeta.addEventListener("click", () => abrir(imagen));
    const placa = nodo("span", undefined, "placa");
    const mini = new Image();
    mini.alt = "";
    mini.loading = "lazy";
    mini.src = url("/imagen", libro.id, imagen.id, { mini: 1, v: imagen.cache });
    placa.append(mini);
    if (imagen.revision) placa.append(nodo("span", "En revisión", "marca-revision"));
    const cabecera = imagen.capitulos.map(capitulo).join(" · ") || imagen.tipo;
    tarjeta.append(placa, nodo("span", cabecera, "rotulo"), nodo("strong", imagen.titulo));
    return tarjeta;
  }));
  if (!visibles.length) $("galeria").append(nodo("p", "Ninguna imagen coincide con los filtros."));
}

function cargarCapitulos() {
  const capitulos = [...new Set(inventario.flatMap((imagen) => imagen.capitulos))].sort();
  const actual = $("capitulo").value;
  $("capitulo").replaceChildren(new Option("Todos los capítulos", ""), ...capitulos.map((pagina) =>
    new Option(`${capitulo(pagina)}${pagina.startsWith("cap") ? " · " + pagina.slice(6, -4).replaceAll("-", " ") : ""}`, pagina)
  ));
  if (capitulos.includes(actual)) $("capitulo").value = actual;
}

async function seleccionar(nuevo) {
  const intento = ++seleccion;
  const cambio = libro?.id !== nuevo.id;
  libro = nuevo;
  for (const boton of $("libros").children) {
    boton.toggleAttribute("aria-current", boton.dataset.libro === libro.id);
  }
  $("libro-titulo").textContent = libro.titulo;
  $("libro-version").textContent = `Libro ${libro.numero} / ${libro.version}`;
  if (cambio) {
    $("capitulo").replaceChildren(new Option("Todos los capítulos", ""));
    const consulta = new URLSearchParams({ libro: libro.id });
    history.replaceState(null, "", `/?${consulta}`);
  }
  $("recuento").textContent = "Cargando imágenes…";
  inventario = [];
  $("galeria").replaceChildren();
  try {
    const imagenes = await api(url("/api/libro", nuevo.id));
    if (intento !== seleccion) return;
    inventario = imagenes;
    cargarCapitulos();
    pintarGaleria();
  } catch (error) {
    if (intento === seleccion) mensaje("recuento", error.message, true);
  }
}

function textarea(label, valor, clave) {
  const campo = nodo("textarea");
  campo.rows = 3;
  campo.value = valor;
  campo.dataset.campo = clave;
  campo.maxLength = 5000;
  const etiqueta = nodo("label", label);
  etiqueta.append(campo);
  return etiqueta;
}

function campos() {
  $("campos").replaceChildren();
  if (detalle.id.startsWith("cover/") || !detalle.usos.length) {
    $("campos").append(textarea("Pie para la galería", detalle.ficha?.datos?.pie_de_galeria || "", "pie_local"));
    $("campos").append(nodo("p", "Este archivo no tiene un pie de figura publicado.", "detalles"));
    for (const uso of detalle.usos) $("campos").append(nodo("p", `${uso.pagina}:${uso.linea}`, "detalles"));
    return;
  }
  for (const uso of detalle.usos) {
    const bloque = nodo("section", undefined, "uso");
    bloque.append(nodo("h3", uso.seccion || capitulo(uso.pagina)));
    bloque.append(nodo("p", `${uso.pagina}:${uso.linea}${uso.identificador ? ` · #${uso.identificador}` : ""}${uso.ancho ? ` · ancho ${uso.ancho}` : ""}`, "detalles"));
    bloque.append(textarea("Pie de figura (Markdown)", uso.pie, "pie"));
    bloque.append(textarea("Texto alternativo", uso.alternativo, "alternativo"));
    if (uso.revision) {
      const nota = nodo("div", undefined, "motivo");
      nota.append(nodo("strong", "En revisión"), nodo("span", uso.motivo || "No hay motivo anotado en el pie."));
      const quitar = nodo("input");
      quitar.type = "checkbox";
      quitar.dataset.campo = "retirar";
      const etiqueta = nodo("label", undefined, "casilla");
      etiqueta.append(quitar, "Retirar la marca al guardar");
      bloque.append(nota, etiqueta);
    }
    if (uso.contexto) {
      const contexto = nodo("details");
      contexto.append(nodo("summary", "Contexto en el capítulo"), nodo("pre", uso.contexto));
      bloque.append(contexto);
    }
    $("campos").append(bloque);
  }
}

function mostrarFichaTecnica(ficha) {
  $("procedencia").open = false;
  const cuadro = $("ficha-tecnica");
  cuadro.replaceChildren();
  if (!ficha) {
    cuadro.append(nodo("p", "Esta imagen no tiene ficha .prompt.md."));
    return;
  }
  const datos = ficha.datos;
  cuadro.append(nodo("p", [datos.tipo, datos.estado, ficha.ruta].filter(Boolean).join(" · "), "detalles"));
  if (ficha.error) cuadro.append(nodo("p", ficha.error, "motivo"));
  cuadro.append(nodo("pre", ficha.original));
}

function prepararPrompts(prompts) {
  borradores = new Map();
  $("prompt").value = "";
  $("estado-encargo").replaceChildren();
  $("estado-encargo").removeAttribute("data-error");
  $("metodo").hidden = !prompts.metodo;
  $("metodo").textContent = prompts.metodo || "";
  $("con-prompt").hidden = Boolean(prompts.metodo);
  if (prompts.metodo) return;
  borradores.set("editar", prompts.editar);
  borradores.set("recrear", prompts.recrear);
  const opciones = [new Option("Corregir adjuntando el original", "editar"), new Option("Recrear desde cero", "recrear")];
  for (const [indice, original] of prompts.guardados.entries()) {
    const clave = `ficha-${indice}`;
    borradores.set(clave, original);
    opciones.push(new Option(`Prompt de la ficha ${indice + 1} · sin adjunto`, clave));
  }
  $("modo").replaceChildren(...opciones);
  $("prompt").value = borradores.get($("modo").value);
}

async function abrir(imagen) {
  const intento = ++apertura;
  const idLibro = libro.id;
  try {
    const nueva = await api(url("/api/figura", idLibro, imagen.id));
    if (intento !== apertura || idLibro !== libro.id) return;
    detalle = { ...nueva, libro: idLibro };
    editado = false;
    $("ficha-libro").textContent = `Libro ${libro.numero} / ${detalle.nombre}`;
    $("ficha-titulo").textContent = detalle.usos.find((uso) => uso.pie)?.pie || imagen.titulo;
    const original = url("/imagen", idLibro, imagen.id, { v: detalle.cache });
    $("original").src = original;
    $("original").alt = detalle.usos.find((uso) => uso.alternativo)?.alternativo || imagen.titulo;
    $("ampliar").href = original;
    $("propiedades").textContent = [
      detalle.formato, detalle.dimensiones.join(" × ") + (detalle.dimensiones.length ? " px" : ""),
      `${Math.round(detalle.bytes / 1024)} KiB`, detalle.destino,
    ].filter(Boolean).join(" · ");
    campos();
    mostrarFichaTecnica(detalle.ficha);
    prepararPrompts(detalle.prompts);
    mostrarPropuesta(null);
    mensaje("estado-guardado", "");
    const trabajo = trabajos.get(claveTrabajo());
    if (trabajo?.resultado) mostrarPropuesta(trabajo.resultado);
    if (trabajo?.estado) mensaje("estado-encargo", trabajo.estado, trabajo.error);
    actualizarBotones();
    if (!dialogo.open) dialogo.showModal();
    dialogo.scrollTop = 0;
  } catch (error) {
    mensaje(dialogo.open ? "estado-guardado" : "recuento", error.message, true);
  }
}

function claveTrabajo() {
  return detalle && `${detalle.libro}/${detalle.id}`;
}

function actualizarBotones() {
  const pendiente = trabajos.get(claveTrabajo())?.pendiente;
  $("generar").disabled = guardando || !conectada || pendiente || !$("prompt").value.trim();
  $("generar").title = conectada ? "" : "Conecta la extensión del taller en este navegador.";
  $("guardar").disabled = guardando || !(editado || propuesta);
}

function mostrarPropuesta(nueva) {
  propuesta = nueva;
  $("figura-nueva").hidden = !propuesta;
  $("origen-nuevo").hidden = !propuesta;
  $("origen").value = propuesta?.origen || "local";
  if (propuesta) $("propuesta").src = propuesta.url;
  else $("propuesta").removeAttribute("src");
  $("archivo-nuevo").textContent = propuesta?.nombre || "";
  actualizarBotones();
}

function dataUrl(archivo) {
  return new Promise((resolver, rechazar) => {
    const lector = new FileReader();
    lector.onerror = () => rechazar(new Error("No se pudo leer el archivo."));
    lector.onload = () => resolver(lector.result);
    lector.readAsDataURL(archivo);
  });
}

async function importar(archivo, nombre = archivo?.name) {
  if (!archivo || !dialogo.open || guardando) return;
  const destino = detalle;
  try {
    if (detalle.formato === "SVG") throw new Error("Esta figura se dibuja por código: cambia su máster y regenérala.");
    if (!formatosImagen.has(archivo.type) || archivo.size > 16 * 1024 * 1024) {
      throw new Error("Elige un archivo PNG, JPEG o WebP de hasta 16 MiB.");
    }
    const contenido = await dataUrl(archivo);
    const prueba = new Image();
    prueba.src = contenido;
    await prueba.decode();
    if (prueba.naturalWidth * prueba.naturalHeight > 36_000_000) throw new Error("La imagen supera los 36 megapíxeles.");
    if (detalle !== destino || !dialogo.open || guardando) return;
    mostrarPropuesta({
      url: contenido, nombre: `${nombre} · ${prueba.naturalWidth} × ${prueba.naturalHeight} px`,
      origen: "local", encargo: "",
    });
    mensaje("estado-guardado", "Propuesta lista para comparar.");
  } catch (error) {
    if (detalle === destino) mensaje("estado-guardado", error.message || "No se pudo abrir la imagen.", true);
  }
}

function pegarImagen(imagen) {
  return importar(imagen, `Portapapeles.${formatosImagen.get(imagen.type)}`);
}

async function leerPortapapeles() {
  const destino = detalle;
  const mismaFicha = () => detalle === destino && dialogo.open && !guardando;
  try {
    const copiado = await navigator.clipboard.read();
    for (const elemento of copiado) {
      const tipo = elemento.types.find((formato) => formatosImagen.has(formato));
      if (!tipo) continue;
      const imagen = await elemento.getType(tipo);
      if (mismaFicha()) await pegarImagen(imagen);
      return;
    }
    if (mismaFicha()) mensaje("estado-guardado", "El portapapeles no contiene una imagen PNG, JPEG o WebP.", true);
  } catch {
    if (mismaFicha()) mensaje("estado-guardado", "El navegador no ha permitido leer el portapapeles. Pulsa Ctrl+V o ⌘+V fuera de un campo de texto.", true);
  }
}

async function guardar() {
  const cambios = Array.from($("campos").querySelectorAll(".uso"), (uso) => ({
    pie: uso.querySelector('[data-campo="pie"]').value,
    alternativo: uso.querySelector('[data-campo="alternativo"]').value,
    retirar: Boolean(uso.querySelector('[data-campo="retirar"]')?.checked),
  }));
  const payload = { huella: detalle.huella, usos: cambios.length ? cambios : detalle.usos };
  const local = $("campos").querySelector('[data-campo="pie_local"]');
  if (local) payload.pie_local = local.value;
  if (propuesta) {
    payload.imagen = propuesta.url.split(",", 2)[1];
    payload.origen = $("origen").value;
    payload.encargo = payload.origen === "chatgpt" ? propuesta.encargo : "";
  }
  const actual = detalle;
  guardando = true;
  document.querySelector(".interior-ficha").inert = true;
  mensaje("estado-guardado", "Guardando…");
  actualizarBotones();
  try {
    const resultado = await api(url("/api/figura", actual.libro, actual.id), {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-Taller": token },
      body: JSON.stringify(payload),
    });
    trabajos.delete(claveTrabajo());
    const imagen = inventario.find((entrada) => entrada.id === actual.id);
    await seleccionar(libro);
    await abrir(inventario.find((entrada) => entrada.id === actual.id) || imagen);
    mensaje("estado-guardado", resultado.copia ? `${resultado.mensaje} Copia: ${resultado.copia}` : resultado.mensaje);
  } catch (error) {
    mensaje("estado-guardado", error.message, true);
  } finally {
    guardando = false;
    document.querySelector(".interior-ficha").inert = false;
    actualizarBotones();
  }
}

function emitir(accion, contenido = {}) {
  window.postMessage({ canal, direccion: "taller", accion, ...contenido }, location.origin);
}

async function generar() {
  const clave = claveTrabajo();
  const actual = detalle;
  const modo = $("modo").value;
  const encargo = $("prompt").value.trim();
  const trabajo = { id: crypto.randomUUID(), encargo, pendiente: true, estado: "Abriendo ChatGPT…" };
  trabajos.set(clave, trabajo);
  actualizarBotones();
  mensaje("estado-encargo", trabajo.estado);
  try {
    let archivo = null;
    if (modo === "editar") {
      const respuesta = await fetch(url("/imagen", actual.libro, actual.id, { v: actual.cache }));
      if (!respuesta.ok) throw new Error("No se pudo preparar la imagen original.");
      const blob = await respuesta.blob();
      if (blob.size > 16 * 1024 * 1024) throw new Error("El original supera los 16 MiB. Usa el modo sin adjunto.");
      archivo = { url: await dataUrl(blob), nombre: actual.nombre };
    }
    emitir("generar", { id: trabajo.id, encargo, archivo });
    setTimeout(() => {
      if (trabajo.pendiente) actualizarTrabajo(trabajo, clave, { error: "No llegó el resultado. Comprueba el chat abierto e impórtalo si ya está listo." });
    }, 530_000);
  } catch (error) {
    actualizarTrabajo(trabajo, clave, { error: error.message });
  }
}

function actualizarTrabajo(trabajo, clave, evento) {
  trabajo.pendiente = !(evento.error || evento.imagen);
  trabajo.estado = evento.error || evento.estado || "Propuesta recibida. Compárala antes de guardar.";
  trabajo.error = Boolean(evento.error);
  if (evento.imagen) {
    trabajo.resultado = { ...evento.imagen, origen: "chatgpt", encargo: trabajo.encargo };
    if (clave === claveTrabajo() && dialogo.open && !propuesta) mostrarPropuesta(trabajo.resultado);
  }
  if (clave === claveTrabajo() && dialogo.open) {
    let estado = trabajo.estado;
    if (evento.imagen && propuesta !== trabajo.resultado) {
      estado = "ChatGPT devolvió otra propuesta. Quita la actual para comparar la nueva.";
    }
    mensaje("estado-encargo", estado, trabajo.error);
    actualizarBotones();
  }
}

window.addEventListener("message", (evento) => {
  if (evento.source !== window || evento.origin !== location.origin) return;
  const datos = evento.data;
  if (datos?.canal !== canal || datos.direccion !== "extension") return;
  if (datos.accion === "conectada") {
    conectada = true;
    $("conexion").setAttribute("data-conectada", "");
    $("estado-navegador").textContent = "Navegador conectado";
    if (datos.version) $("conexion").title = `Extensión del taller · ${datos.version}`;
    actualizarBotones();
  } else if (datos.accion === "progreso") {
    for (const [clave, trabajo] of trabajos) {
      if (trabajo.id === datos.id && trabajo.pendiente) actualizarTrabajo(trabajo, clave, datos);
    }
  }
});

function cerrar() {
  if (guardando || ((editado || propuesta) && !window.confirm("¿Cerrar sin guardar estos cambios?"))) return;
  dialogo.close();
}

$("cerrar").addEventListener("click", cerrar);
dialogo.addEventListener("cancel", (evento) => { evento.preventDefault(); cerrar(); });
$("conexion").addEventListener("click", () => $("ayuda").showModal());
$("buscar").addEventListener("input", pintarGaleria);
$("capitulo").addEventListener("change", pintarGaleria);
$("filtro").addEventListener("change", pintarGaleria);
$("campos").addEventListener("input", () => { editado = true; actualizarBotones(); });
$("modo").addEventListener("change", () => { $("prompt").value = borradores.get($("modo").value); actualizarBotones(); });
$("prompt").addEventListener("input", () => { borradores.set($("modo").value, $("prompt").value); actualizarBotones(); });
$("importar").addEventListener("change", (evento) => {
  importar(evento.target.files[0]);
  evento.target.value = "";
});
$("pegar").addEventListener("click", leerPortapapeles);
dialogo.addEventListener("paste", (evento) => {
  if (evento.target.closest('textarea, input:not([type="file"]), [contenteditable="true"]')) return;
  const imagen = Array.from(evento.clipboardData?.files || []).find((archivo) => formatosImagen.has(archivo.type));
  if (!imagen) return;
  evento.preventDefault();
  pegarImagen(imagen);
});
$("soltar").addEventListener("dragover", (evento) => {
  evento.preventDefault();
  $("soltar").setAttribute("data-arrastre", "");
});
$("soltar").addEventListener("dragleave", () => $("soltar").removeAttribute("data-arrastre"));
$("soltar").addEventListener("drop", (evento) => {
  evento.preventDefault();
  $("soltar").removeAttribute("data-arrastre");
  importar(evento.dataTransfer.files[0]);
});
$("descartar").addEventListener("click", () => {
  const trabajo = trabajos.get(claveTrabajo());
  if (trabajo?.resultado === propuesta) delete trabajo.resultado;
  mostrarPropuesta(trabajo?.resultado || null);
});
$("guardar").addEventListener("click", guardar);
$("generar").addEventListener("click", generar);
$("copiar").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText($("prompt").value);
    mensaje("estado-encargo", "Prompt copiado.");
  } catch {
    $("prompt").select();
    mensaje("estado-encargo", "Seleccionado. Usa Ctrl+C para copiar.");
  }
});

async function iniciar() {
  emitir("hola");
  setTimeout(() => {
    if (!conectada) $("estado-navegador").textContent = "Conectar navegador";
  }, 1000);
  try {
    const datos = await api("/api/libros");
    token = datos.token;
    const preferido = new URLSearchParams(location.search).get("libro");
    for (const entrada of datos.libros) {
      const boton = nodo("button", undefined, "libro");
      boton.type = "button";
      boton.dataset.libro = entrada.id;
      boton.append(nodo("b", entrada.numero), nodo("span", entrada.titulo));
      boton.addEventListener("click", () => seleccionar(entrada));
      $("libros").append(boton);
    }
    const primero = datos.libros.find((entrada) => entrada.id === preferido) || datos.libros[0];
    if (primero) await seleccionar(primero);
    else $("libro-titulo").textContent = "No se encontraron libros.";
  } catch (error) {
    mensaje("recuento", error.message, true);
  }
}

iniciar();
