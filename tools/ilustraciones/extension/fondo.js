"use strict";

importScripts("imagen.js");

const taller = "http://127.0.0.1:8765/";
const chat = "https://chatgpt.com/";
const esperar = (ms) => new Promise((resolver) => setTimeout(resolver, ms));

async function abrirChat(datos, remitente) {
  if (
    typeof datos.id !== "string" || !/^[0-9a-f-]{36}$/.test(datos.id) ||
    typeof datos.encargo !== "string" || !datos.encargo.trim() || datos.encargo.length > 20_000
  ) throw new Error("El encargo está vacío o supera los 20.000 caracteres.");
  if (datos.archivo && (
    typeof datos.archivo.nombre !== "string" || typeof datos.archivo.url !== "string" ||
    !/^data:image\/(?:jpeg|png|webp);base64,/.test(datos.archivo.url) ||
    datos.archivo.url.length > Math.ceil(ImagenSPL.max * 4 / 3) + 32
  )) throw new Error("El original debe ser PNG, JPEG o WebP de hasta 16 MiB.");

  const pestaña = await chrome.tabs.create({ url: chat, active: true });
  const clave = `chat-${pestaña.id}`;
  await chrome.storage.session.set({ [clave]: {
    id: datos.id, taller: remitente.tab.id, encargo: datos.encargo, vence: Date.now() + 520_000,
  } });
  for (let intento = 0; intento < 40; intento++) {
    try {
      if (await chrome.tabs.sendMessage(pestaña.id, {
        accion: "encargo", id: datos.id, encargo: datos.encargo, archivo: datos.archivo,
      })) return;
    } catch {
      // El script se instala cuando termina de cargar la pestaña dedicada.
    }
    await esperar(400);
  }
  await chrome.storage.session.remove(clave);
  throw new Error("No se pudo conectar con la pestaña de ChatGPT. Comprueba que cargó y que tu sesión está activa.");
}

async function reenviar(datos, remitente) {
  const clave = `chat-${remitente.tab.id}`;
  const trabajo = (await chrome.storage.session.get(clave))[clave];
  if (!trabajo || trabajo.id !== datos.id) return;
  if (datos.error || datos.imagen) await chrome.storage.session.remove(clave);
  try {
    await chrome.tabs.sendMessage(trabajo.taller, datos);
    if (datos.imagen && remitente.tab.active) await chrome.tabs.update(trabajo.taller, { active: true });
  } catch {
    // El chat dedicado conserva la imagen si se ha cerrado el taller.
  }
}

async function seguir(datos, remitente) {
  const clave = `chat-${remitente.tab.id}`;
  const trabajo = (await chrome.storage.session.get(clave))[clave];
  if (!trabajo || trabajo.vence < Date.now()) return null;
  if (datos.accion === "seguir") {
    if (trabajo.id !== datos.id) return null;
    trabajo.seguir = true;
    await chrome.storage.session.set({ [clave]: trabajo });
  }
  return trabajo.seguir ? { id: trabajo.id, encargo: trabajo.encargo, vence: trabajo.vence } : null;
}

async function imagenPublica(datos, remitente) {
  const clave = `chat-${remitente.tab.id}`;
  const trabajo = (await chrome.storage.session.get(clave))[clave];
  if (!trabajo || trabajo.id !== datos.id) throw new Error("El encargo ya no está activo.");
  const url = new URL(datos.url);
  if (!ImagenSPL.enCDN(url)) {
    throw new Error("El resultado no está en un servidor de imágenes admitido.");
  }
  const respuesta = await fetch(url.href, { credentials: "omit", signal: AbortSignal.timeout(15_000) });
  if (!ImagenSPL.enCDN(new URL(respuesta.url))) {
    throw new Error("El resultado salió del servidor de imágenes admitido.");
  }
  return ImagenSPL.leer(respuesta);
}

chrome.runtime.onMessage.addListener((datos, remitente, responder) => {
  if (remitente.id !== chrome.runtime.id || remitente.frameId !== 0 || !remitente.tab) return;
  let tarea;
  if (remitente.url?.startsWith(taller) && datos.accion === "generar") tarea = abrirChat(datos, remitente);
  if (remitente.url?.startsWith(chat) && datos.accion === "progreso") tarea = reenviar(datos, remitente);
  if (remitente.url?.startsWith(chat) && ["seguir", "reanudar"].includes(datos.accion)) tarea = seguir(datos, remitente);
  if (remitente.url?.startsWith(chat) && datos.accion === "imagen-publica") tarea = imagenPublica(datos, remitente);
  if (!tarea) return;
  tarea.then((resultado) => responder({ resultado }), (error) => responder({ error: error.message }));
  return true;
});

chrome.tabs.onRemoved.addListener(async (tabId) => {
  const clave = `chat-${tabId}`;
  const trabajo = (await chrome.storage.session.get(clave))[clave];
  if (!trabajo) return;
  await chrome.storage.session.remove(clave);
  await chrome.tabs.sendMessage(trabajo.taller, {
    accion: "progreso", id: trabajo.id, error: "Se cerró la pestaña de generación.",
  }).catch(() => {});
});
