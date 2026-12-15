"use strict";

const ImagenSPL = (() => {
  const max = 16 * 1024 * 1024;
  const enCDN = (url) => url.protocol === "https:" &&
    (url.hostname === "oaiusercontent.com" || url.hostname.endsWith(".oaiusercontent.com"));

  function tipo(datos) {
    if ([137, 80, 78, 71, 13, 10, 26, 10].every((valor, indice) => datos[indice] === valor)) return "png";
    if (datos[0] === 255 && datos[1] === 216 && datos[2] === 255) return "jpeg";
    const texto = String.fromCharCode(...datos.subarray(0, 12));
    if (texto.startsWith("RIFF") && texto.endsWith("WEBP")) return "webp";
    throw new Error("ChatGPT no devolvió un PNG, JPEG o WebP.");
  }

  async function leer(respuesta) {
    if (!respuesta.ok || !respuesta.body) throw new Error("La imagen de ChatGPT no se pudo descargar.");
    if (Number(respuesta.headers.get("content-length")) > max) throw new Error("El resultado supera los 16 MiB.");
    // ChatGPT también puede servir los raster descargables como application/octet-stream.
    const lector = respuesta.body.getReader();
    const trozos = [];
    let bytes = 0;
    for (;;) {
      const { done, value } = await lector.read();
      if (done) break;
      bytes += value.length;
      if (bytes > max) {
        await lector.cancel();
        throw new Error("El resultado supera los 16 MiB.");
      }
      trozos.push(value);
    }
    const datos = new Uint8Array(bytes);
    let posicion = 0;
    for (const trozo of trozos) {
      datos.set(trozo, posicion);
      posicion += trozo.length;
    }
    return `data:image/${tipo(datos)};base64,${datos.toBase64()}`;
  }

  return { max, enCDN, leer };
})();
