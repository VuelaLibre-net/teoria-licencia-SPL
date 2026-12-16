"use strict";

(() => {
  const origen = "http://127.0.0.1:8765";
  if (location.origin !== origen) return;
  const canal = "taller-spl";
  const informar = (datos) => window.postMessage({ ...datos, canal, direccion: "extension" }, origen);
  window.addEventListener("message", async (evento) => {
    if (evento.source !== window || evento.origin !== origen) return;
    const datos = evento.data;
    if (datos?.canal !== canal || datos.direccion !== "taller") return;
    if (datos.accion === "hola") informar({ accion: "conectada", version: chrome.runtime.getManifest().version });
    if (datos.accion === "generar") {
      try {
        const respuesta = await chrome.runtime.sendMessage({
          accion: "generar", id: datos.id, encargo: datos.encargo, archivo: datos.archivo,
        });
        if (respuesta?.error) informar({ accion: "progreso", id: datos.id, error: respuesta.error });
      } catch {
        informar({ accion: "progreso", id: datos.id, error: "Recarga el taller para volver a conectar la extensión." });
      }
    }
  });
  chrome.runtime.onMessage.addListener((datos, remitente) => {
    if (remitente.id === chrome.runtime.id && datos.accion === "progreso") informar(datos);
  });
})();
