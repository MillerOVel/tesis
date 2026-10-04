// Chat del cliente: pinta el mensaje al enviarlo, muestra "escribiendo…" mientras responde el
// asistente, vista previa de la foto adjunta, sugerencias y Enter para enviar.
(() => {
  const $ = (id) => document.getElementById(id);
  const form = $("redactor");
  const mensajes = $("mensajes");
  const texto = $("texto");
  const imagen = $("imagen");
  const enviar = $("enviar");
  const adjunto = $("adjunto");
  let urlVista = null;

  const hora = () => new Date().toLocaleTimeString("es-PE", { hour: "2-digit", minute: "2-digit", hour12: false });
  const alFinal = () => (mensajes.scrollTop = mensajes.scrollHeight);

  function ajustarAltura() {
    texto.style.height = "auto";
    texto.style.height = Math.min(texto.scrollHeight, 140) + "px";
    texto.style.overflowY = texto.scrollHeight > 140 ? "auto" : "hidden";
  }
  function actualizarBoton() {
    enviar.disabled = !texto.value.trim() && !imagen.files.length;
  }
  function quitarAdjunto() {
    imagen.value = "";
    adjunto.hidden = true;
    if (urlVista) URL.revokeObjectURL(urlVista);
    urlVista = null;
    actualizarBoton();
  }

  imagen.addEventListener("change", () => {
    const archivo = imagen.files[0];
    if (!archivo) return quitarAdjunto();
    urlVista = URL.createObjectURL(archivo);
    $("adjunto-vista").src = urlVista;
    $("adjunto-nombre").textContent = archivo.name;
    adjunto.hidden = false;
    actualizarBoton();
    texto.focus();
  });
  $("quitar-adjunto").addEventListener("click", quitarAdjunto);

  texto.addEventListener("input", () => { ajustarAltura(); actualizarBoton(); });
  texto.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && !e.isComposing) {
      e.preventDefault();
      if (!enviar.disabled) form.requestSubmit();
    }
  });

  document.querySelectorAll("[data-sugerencia]").forEach((b) =>
    b.addEventListener("click", () => {
      texto.value = b.dataset.sugerencia;
      actualizarBoton();
      form.requestSubmit();
    })
  );
  document.querySelectorAll("[data-elegir-foto]").forEach((b) => b.addEventListener("click", () => imagen.click()));

  // Al enviar: burbuja del cliente y "escribiendo…" (los datos ya se tomaron del formulario).
  form.addEventListener("htmx:beforeSend", () => {
    $("sugerencias")?.remove();
    const burbuja = document.createElement("div");
    burbuja.className = "mensaje cliente";
    burbuja.innerHTML = '<div class="burbuja"></div>';
    const cuerpo = burbuja.firstChild;
    if (urlVista) {
      const img = document.createElement("img");
      img.src = urlVista;
      img.alt = "Foto enviada";
      cuerpo.appendChild(img);
      urlVista = null; // la burbuja la sigue usando
    }
    if (texto.value.trim()) {
      const t = document.createElement("div");
      t.className = "texto";
      t.textContent = texto.value.trim();
      cuerpo.appendChild(t);
    }
    const h = document.createElement("span");
    h.className = "hora";
    h.textContent = hora();
    cuerpo.appendChild(h);
    mensajes.appendChild(burbuja);

    const escribiendo = document.createElement("div");
    escribiendo.className = "mensaje agente escribiendo";
    escribiendo.id = "escribiendo";
    escribiendo.setAttribute("aria-label", "El asistente está escribiendo");
    escribiendo.innerHTML = '<div class="burbuja"><span></span><span></span><span></span></div>';
    mensajes.appendChild(escribiendo);

    texto.value = "";
    imagen.value = "";
    adjunto.hidden = true;
    ajustarAltura();
    enviar.disabled = true;
    alFinal();
  });

  form.addEventListener("htmx:afterRequest", (e) => {
    $("escribiendo")?.remove();
    if (!e.detail.successful) {
      const aviso = document.createElement("div");
      aviso.className = "mensaje sistema";
      aviso.textContent = "No se pudo enviar el mensaje. Revisa tu conexión e inténtalo de nuevo.";
      mensajes.appendChild(aviso);
    }
    actualizarBoton();
    alFinal();
    if (matchMedia("(pointer: fine)").matches) texto.focus();
  });

  actualizarBoton();
})();
