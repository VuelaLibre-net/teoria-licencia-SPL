"use strict";

(() => {
  const intervalo = (ms) => new Promise((resolver) => setTimeout(resolver, ms));
  const campoTexto = 'textarea, input[type="text"], [contenteditable]:not([contenteditable="false"])';
  const editoresConocidos = [
    "#prompt-textarea", '[name="prompt-textarea"]', '[data-testid="prompt-textarea"]',
    '[data-testid="composer-input"]', '[data-testid="composer-text-input"]',
  ];
  const selectorEnviar = [
    '[data-testid="send-button"]', '[data-testid="composer-send-button"]',
    'button[aria-label="Send prompt" i]', 'button[aria-label="Send message" i]',
    'button[aria-label="Enviar mensaje" i]', 'button[aria-label="Enviar prompt" i]',
    'button[aria-label="Enviar indicación" i]', 'button[aria-label="Enviar solicitud" i]',
    'button[aria-label="Enviar" i]', 'button[aria-label="Send" i]', "button#composer-submit-button",
    'button[data-testid="composer-submit-button"]',
  ].join(", ");
  const selectorParar = [
    '[data-testid="stop-button"]', 'button[aria-label="Stop generating" i]',
    'button[aria-label="Detener generación" i]', 'button[aria-label="Detener la generación" i]',
  ].join(", ");
  const selectorAdjuntar = [
    '[data-testid="composer-plus-btn"]', 'button[aria-label="Add photos and files" i]',
    'button[aria-label="Añadir fotos y archivos" i]', 'button[aria-label="Agregar fotos y archivos" i]',
  ].join(", ");
  const zonasEditor = [
    "#thread-bottom-container", '[data-testid="composer"]', '[data-type="unified-composer"]',
    `form:has(${selectorEnviar}, ${selectorAdjuntar})`,
  ].join(", ");
  const turnosUsuario = '[data-message-author-role="user"], [data-turn="user"], [data-turn-role="user"]';
  const turnosChatGPT = '[data-message-author-role="assistant"], [data-turn="assistant"], [data-turn-role="assistant"]';
  const imagenGenerada = [
    'img[alt^="Generated image" i]', 'img[alt^="Image generated" i]',
    'img[alt^="Imagen generada" i]', 'img[alt^="Imagen creada" i]',
    '[data-testid="generated-image"] img', '[data-testid="image-gen-result"] img',
  ].join(", ");
  const paginaNueva = /^\/(?:[a-z]{2}(?:-[a-z]{2,4})?\/?)?$/i;
  let ocupado = false;

  function visible(elemento) {
    return Boolean(
      elemento && !elemento.closest('[hidden], [inert], [aria-hidden="true"]') &&
      elemento.checkVisibility({ visibilityProperty: true }) &&
      Array.from(elemento.getClientRects()).some(({ width, height }) => width > 0 && height > 0)
    );
  }

  function campoEditable(elemento) {
    return visible(elemento) && (
      elemento.matches("textarea, input") ? !elemento.disabled && !elemento.readOnly : elemento.isContentEditable
    );
  }

  function localizarEditor() {
    // ChatGPT puede conservar el textarea original oculto al montar el editor enriquecido.
    for (const selector of editoresConocidos) {
      for (const nodo of document.querySelectorAll(selector)) {
        if (nodo.matches(campoTexto) && campoEditable(nodo)) return nodo;
        const hijo = Array.from(nodo.querySelectorAll(campoTexto)).find(campoEditable);
        if (hijo) return hijo;
      }
    }
    const campos = Array.from(document.querySelectorAll(campoTexto)).filter(campoEditable);
    const compositor = campos.filter((campo) => campo.closest(zonasEditor));
    if (compositor.length === 1) return compositor[0];
    // Como último recurso, exige una etiqueta de composición dentro de la vista principal.
    // Así se excluyen la búsqueda, los ajustes y otros cuadros de texto.
    const textoEnvio = /(?:ask anything|ask chatgpt|message chatgpt|send a message|type a message|pregunta lo que quieras|pregunta a chatgpt|pregunta cualquier cosa|envía un mensaje|escribe un mensaje|escribe tu mensaje)/i;
    const etiquetados = campos.filter((campo) => {
      if (!campo.closest('main, [role="main"]')) return false;
      return ["aria-label", "placeholder", "data-placeholder"].some((atributo) =>
        textoEnvio.test(campo.getAttribute(atributo) || campo.firstElementChild?.getAttribute(atributo) || "")
      );
    });
    return etiquetados.length === 1 ? etiquetados[0] : null;
  }

  async function hasta(comprobar, tiempo, fallo) {
    const fin = Date.now() + tiempo;
    while (Date.now() < fin) {
      const resultado = comprobar();
      if (resultado) return resultado;
      await intervalo(450);
    }
    throw new Error(typeof fallo === "function" ? fallo() : fallo);
  }

  const informar = (id, datos) => chrome.runtime.sendMessage({ accion: "progreso", id, ...datos });

  function sinSesion() {
    return Array.from(document.querySelectorAll('header a, header button, [data-testid="login-button"], [data-testid="signup-button"]')).some(
      (control) => visible(control) && /^(log in|login|sign up|inicia sesión|iniciar sesión|registrarse)$/i.test(control.textContent.trim())
    );
  }

  async function adjuntar(archivo, editor) {
    const buscarEntrada = () => {
      const entradas = Array.from(document.querySelectorAll('input[type="file"]:not([webkitdirectory]):not([disabled])'));
      return entradas.find((entrada) => entrada.id === "upload-files") ||
        entradas.find((entrada) => entrada.accept.includes("image/")) || entradas.find((entrada) => !entrada.accept);
    };
    let entrada = buscarEntrada();
    if (!entrada) {
      Array.from(document.querySelectorAll(selectorAdjuntar)).find(visible)?.click();
      entrada = await hasta(buscarEntrada, 4500, "No se encontró el control para adjuntar. Puedes adjuntar y continuar en la pestaña de ChatGPT.");
    }
    const [cabecera, datos] = archivo.url.split(",", 2);
    const tipo = cabecera.slice(5, -7);
    const base = editor.closest(zonasEditor) || editor.closest("form") || entrada.parentElement;
    const quitar = '[data-testid*="remove-attachment"], [aria-label*="remove file" i], [aria-label*="quitar archivo" i], [aria-label*="eliminar archivo" i], [aria-label*="remove attachment" i]';
    const previas = new Set(base.querySelectorAll("img"));
    const archivos = new DataTransfer();
    archivos.items.add(new File([Uint8Array.fromBase64(datos)], archivo.nombre, { type: tipo }));
    entrada.files = archivos.files;
    entrada.dispatchEvent(new Event("input", { bubbles: true }));
    entrada.dispatchEvent(new Event("change", { bubbles: true }));
    await hasta(() => (
      Array.from(base.querySelectorAll(quitar)).some(visible) || base.textContent.includes(archivo.nombre) ||
      Array.from(base.querySelectorAll("img")).some((img) => !previas.has(img) && visible(img))
    ), 20_000, "ChatGPT no confirmó el adjunto. Revisa la pestaña antes de enviar el encargo.");
  }

  const normalizar = (texto) => texto.replace(/[\u200b\u200c\u200d\ufeff]/g, "").replace(/\s+/g, " ").trim();
  const contenido = (editor) => normalizar(editor.value ?? editor.innerText ?? "");

  function mismoEncargo(editor, encargo) {
    const texto = normalizar(encargo);
    return contenido(editor) === texto || normalizar(editor.textContent || "") === texto;
  }

  function rellenar(editor, encargo) {
    editor.focus();
    if (editor.matches("textarea, input")) {
      const prototipo = editor.matches("textarea") ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
      Object.getOwnPropertyDescriptor(prototipo, "value").set.call(editor, encargo);
      editor.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: encargo }));
    } else {
      document.execCommand("insertText", false, encargo);
    }
    if (!mismoEncargo(editor, encargo)) {
      throw new Error("ChatGPT no aceptó el prompt en su editor.");
    }
  }

  function botonesEnviar(campo) {
    const zonas = new Set([campo.closest("form"), campo.closest(zonasEditor)].filter(Boolean));
    if (!zonas.size) zonas.add(campo.closest('main, [role="main"]') || document);
    const controles = [...zonas].flatMap((zona) => Array.from(zona.querySelectorAll(selectorEnviar)));
    return controles.filter((control) => {
      const rotulo = ["aria-label", "data-testid", "title"].map((nombre) => control.getAttribute(nombre)).join(" ");
      return visible(control) && !control.matches(selectorParar) &&
        !/(?:stop|detener|dictat|dictad|voice|voz|speech|hablar|grabar|cancel|audio)/i.test(rotulo);
    });
  }

  function generando() {
    return Array.from(document.querySelectorAll(selectorParar)).some(visible);
  }

  function enviado(encargo) {
    const inicio = normalizar(encargo).slice(0, 64);
    return Array.from(document.querySelectorAll(turnosUsuario)).some((turno) =>
      normalizar(turno.innerText || turno.textContent).includes(inicio)
    );
  }

  function resultado() {
    if (generando()) return null;
    const candidatas = Array.from(document.querySelectorAll(`:is(${turnosChatGPT}) img, ${imagenGenerada}`))
      .filter((imagen) => !imagen.closest(turnosUsuario) && visible(imagen) &&
        imagen.complete && imagen.naturalWidth >= 256 && imagen.naturalHeight >= 256);
    return candidatas.findLast((imagen) => imagen.matches(imagenGenerada)) || candidatas.at(-1);
  }

  async function recoger(id, imagen) {
    const enlace = imagen.closest("a[download][href]") || imagen.closest("figure")?.querySelector("a[download][href]");
    const direcciones = new Set([enlace?.href, imagen.src, imagen.currentSrc].filter(Boolean));
    for (const direccion of direcciones) {
      try {
        const url = new URL(direccion, location.href);
        if (ImagenSPL.enCDN(url)) {
          const respuesta = await chrome.runtime.sendMessage({ accion: "imagen-publica", id, url: url.href });
          if (respuesta?.resultado) return respuesta.resultado;
        } else if (url.origin === location.origin || url.protocol === "data:") {
          const respuesta = await fetch(url.href, { signal: AbortSignal.timeout(10_000) });
          if (respuesta.url) {
            const destino = new URL(respuesta.url);
            if (destino.origin !== location.origin && !ImagenSPL.enCDN(destino) && destino.protocol !== "data:") continue;
          }
          return await ImagenSPL.leer(respuesta);
        }
      } catch {
        // Si un enlace caduca o redirige, prueba con el raster que ya muestra el chat.
      }
    }
    if (imagen.naturalWidth * imagen.naturalHeight <= 36_000_000) {
      try {
        const lienzo = document.createElement("canvas");
        lienzo.width = imagen.naturalWidth;
        lienzo.height = imagen.naturalHeight;
        lienzo.getContext("2d").drawImage(imagen, 0, 0);
        const archivo = await new Promise((resolver) => lienzo.toBlob(resolver, "image/png"));
        if (archivo) return await ImagenSPL.leer(new Response(archivo));
      } catch {
        // Un recurso de otro origen puede ser visible, pero no legible desde la página.
      }
    }
    throw new Error("ChatGPT mostró la imagen, pero no se pudo traer al comparador. Descárgala desde el chat e impórtala en el taller.");
  }

  async function esperarResultado({ id, encargo, vence }, confirmar) {
    if (!confirmar) {
      await hasta(() => enviado(encargo), Math.max(0, vence - Date.now()),
        "No se detectó el envío del encargo en la pestaña dedicada.");
    }
    await informar(id, { estado: "ChatGPT está generando la imagen…" });
    const imagen = await hasta(resultado, Math.min(300_000, vence - Date.now()),
      "No se detectó una imagen terminada. Revisa el chat e importa su resultado si aparece.");
    const datos = await recoger(id, imagen);
    const extension = /^data:image\/(\w+);/.exec(datos)?.[1]?.replace("jpeg", "jpg");
    await informar(id, { imagen: { url: datos, nombre: `chatgpt-spl.${extension}` } });
  }

  function confirmarEnvio(encargo) {
    if (enviado(encargo)) return true;
    const campo = localizarEditor();
    return generando() && (!campo || !contenido(campo));
  }

  async function accionarEnvio(encargo) {
    const listo = await hasta(() => {
      if (confirmarEnvio(encargo)) return { enviado: true };
      const campo = localizarEditor();
      if (!campo || !mismoEncargo(campo, encargo)) return null;
      const boton = botonesEnviar(campo).find((control) => !control.disabled && control.getAttribute("aria-disabled") !== "true");
      return boton && { boton };
    }, 20_000, "No se encontró un botón de envío habilitado.").catch(() => null);
    if (listo?.enviado) return true;
    if (listo?.boton) {
      listo.boton.click();
    } else {
      const campo = localizarEditor();
      if (confirmarEnvio(encargo)) return true;
      // Enter solo como alternativa a un control que no se reconoce. No ignora un botón deshabilitado.
      if (!campo || !mismoEncargo(campo, encargo) || botonesEnviar(campo).length) return false;
      campo.focus();
      campo.dispatchEvent(new KeyboardEvent("keydown", {
        key: "Enter", code: "Enter", keyCode: 13, bubbles: true, cancelable: true, composed: true,
      }));
    }
    return hasta(() => confirmarEnvio(encargo), 7000, "ChatGPT no confirmó el envío.").catch(() => false);
  }

  const informarError = (id, error) =>
    informar(id, { error: `${error.message} El taller no ha modificado el libro.` }).catch(() => {});

  async function generar({ id, encargo, archivo }) {
    try {
      const editor = await hasta(() => {
        if (sinSesion()) throw new Error("Inicia sesión en ChatGPT con este perfil y vuelve a lanzar el encargo.");
        return localizarEditor();
      }, 35_000, () => {
        const visibles = Array.from(document.querySelectorAll(campoTexto)).filter(campoEditable).length;
        return `ChatGPT no mostró un editor de mensaje reconocible (${visibles} campos de texto editables visibles).`;
      });
      if (!paginaNueva.test(location.pathname) ||
        document.querySelector(`${turnosUsuario}, ${turnosChatGPT}`) || contenido(editor)) {
        throw new Error("El chat no está vacío. El taller solo envía encargos en conversaciones nuevas.");
      }
      rellenar(editor, encargo);
      const seguimiento = await chrome.runtime.sendMessage({ accion: "seguir", id });
      if (!seguimiento?.resultado) throw new Error("No se pudo activar el seguimiento de la imagen.");
      let confirmado;
      let aviso = "Pulsa Enviar en ChatGPT. El taller seguirá pendiente de la imagen.";
      if (archivo) {
        await informar(id, { estado: "Adjuntando el original…" });
        try {
          await adjuntar(archivo, editor);
        } catch {
          aviso = "Comprueba el adjunto y pulsa Enviar en ChatGPT. El taller seguirá pendiente de la imagen.";
          confirmado = false;
        }
      }
      if (confirmado === undefined) {
        await informar(id, { estado: "Enviando el encargo a ChatGPT…" });
        confirmado = await accionarEnvio(encargo);
      }
      if (!confirmado) await informar(id, { estado: aviso });
      await esperarResultado(seguimiento.resultado, confirmado);
    } catch (error) {
      await informarError(id, error);
    }
  }

  chrome.runtime.onMessage.addListener((datos, remitente, responder) => {
    if (remitente.id !== chrome.runtime.id || datos.accion !== "encargo" || ocupado) return;
    ocupado = true;
    responder(true);
    generar(datos);
  });

  chrome.runtime.sendMessage({ accion: "reanudar" }).then(({ resultado: trabajo } = {}) => {
    if (!trabajo || ocupado) return;
    ocupado = true;
    esperarResultado(trabajo, false).catch((error) => informarError(trabajo.id, error));
  }).catch(() => {});
})();
