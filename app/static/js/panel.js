// Comportamiento del panel. Cada bloque se activa solo si la página tiene sus elementos.
(() => {
  const $ = (sel, raiz = document) => raiz.querySelector(sel);
  const $$ = (sel, raiz = document) => [...raiz.querySelectorAll(sel)];
  const sinTildes = (t) => (t || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

  // Notificaciones ------------------------------------------------------------------------
  function notificar(texto, tipo = "ok") {
    let caja = $(".notificaciones");
    if (!caja) {
      caja = document.createElement("div");
      caja.className = "notificaciones";
      caja.setAttribute("role", "status");
      caja.setAttribute("aria-live", "polite");
      document.body.appendChild(caja);
    }
    const toast = document.createElement("div");
    toast.className = `toast ${tipo === "error" ? "error" : ""}`;
    const icono = tipo === "error" ? "alerta" : "check-circulo";
    toast.innerHTML = `<svg class="icono" aria-hidden="true"><use href="#i-${icono}"/></svg><span></span>`;
    toast.querySelector("span").textContent = texto;
    caja.appendChild(toast);
    setTimeout(() => {
      toast.classList.add("saliendo");
      toast.addEventListener("animationend", () => toast.remove(), { once: true });
    }, tipo === "error" ? 6000 : 3200);
  }
  window.notificar = notificar;

  // Aviso que deja el servidor tras guardar (?guardado=…): se muestra y se limpia la URL.
  const aviso = document.body.dataset.aviso;
  if (aviso) {
    notificar(aviso, document.body.dataset.avisoTipo || "ok");
    const url = new URL(location.href);
    ["guardado", "error"].forEach((p) => url.searchParams.delete(p));
    history.replaceState(null, "", url.pathname + url.search + url.hash);
  }

  // Avisos de HTMX (cabecera HX-Trigger: {"aviso": {"texto": "...", "tipo": "ok"}}).
  document.body.addEventListener("aviso", (e) => notificar(e.detail.texto, e.detail.tipo));
  document.body.addEventListener("htmx:beforeRequest", (e) => {
    const boton = e.detail.requestConfig?.triggeringEvent?.submitter || $("[type=submit]", e.detail.elt);
    if (boton) { boton.classList.add("cargando"); boton.disabled = true; }
  });
  document.body.addEventListener("htmx:afterRequest", (e) => {
    $$(".cargando", e.detail.elt).forEach((b) => { b.classList.remove("cargando"); b.disabled = false; });
    if (e.detail.failed && !e.detail.xhr.getResponseHeader("HX-Trigger")) {
      notificar("No se pudo guardar. Revisa tu conexión e inténtalo de nuevo.", "error");
    }
  });

  // Botón de carga en formularios normales (sin HTMX).
  $$("form[data-cargando]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      const boton = e.submitter || $("[type=submit]", form);
      if (boton) { boton.classList.add("cargando"); setTimeout(() => (boton.disabled = true)); }
      const capa = form.dataset.cargando ? $(form.dataset.cargando) : null;
      if (capa) capa.classList.add("activa");
    });
  });

  // Mascota: una frase amable distinta cada vez que el cursor se acerca --------------------
  const FRASES = [
    "¡Hola! 👋", "¡Vamos por esas ventas!", "Tu asistente está atento ✨", "¿Un cafecito y seguimos? ☕",
    "¡Qué bonito catálogo!", "Hoy es un buen día para vender 🌼", "Aquí te acompaño 🦙",
  ];
  $$(".mascota").forEach((m) =>
    m.addEventListener("mouseenter", () => {
      const globo = $("[data-frase]", m);
      const hora = new Date().getHours();
      const saludo = hora < 12 ? "¡Buenos días!" : hora < 19 ? "¡Buenas tardes!" : "¡Buenas noches!";
      const opciones = [saludo, ...FRASES].filter((f) => f !== globo.textContent);
      globo.textContent = opciones[Math.floor(Math.random() * opciones.length)];
    })
  );

  // Tema claro / oscuro --------------------------------------------------------------------
  function temaActual() {
    const elegido = document.documentElement.dataset.theme;
    if (elegido) return elegido;
    return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function pintarBotonesTema() {
    const oscuro = temaActual() === "dark";
    $$("[data-cambiar-tema]").forEach((b) => {
      $("use", b)?.setAttribute("href", oscuro ? "#i-sol" : "#i-luna");
      const texto = $(".texto-tema", b);
      if (texto) texto.textContent = oscuro ? "Modo claro" : "Modo oscuro";
      b.setAttribute("aria-label", oscuro ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
    });
  }
  $$("[data-cambiar-tema]").forEach((b) =>
    b.addEventListener("click", () => {
      const nuevo = temaActual() === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = nuevo;
      try { localStorage.setItem("vende-tema", nuevo); } catch (e) {}
      pintarBotonesTema();
    })
  );
  pintarBotonesTema();

  // Confirmación antes de acciones destructivas -------------------------------------------
  const dialogo = $("#confirmar");
  $$("form[data-confirmar]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      if (!dialogo || form.dataset.confirmado) return;
      e.preventDefault();
      $("#confirmar-titulo", dialogo).textContent = form.dataset.confirmar;
      $("#confirmar-detalle", dialogo).textContent = form.dataset.confirmarDetalle || "Esta acción no se puede deshacer.";
      dialogo.showModal();
      dialogo.onclose = () => {
        if (dialogo.returnValue === "si") { form.dataset.confirmado = "1"; form.requestSubmit(); }
      };
    });
  });

  // Copiar al portapapeles ------------------------------------------------------------------
  $$("[data-copiar]").forEach((boton) =>
    boton.addEventListener("click", async () => {
      const campo = $(boton.dataset.copiar);
      try {
        await navigator.clipboard.writeText(campo.value);
        notificar("Enlace copiado");
      } catch (e) {
        campo.select();
        notificar("Selecciona el enlace y cópialo", "error");
      }
    })
  );

  // Mostrar u ocultar la contraseña ---------------------------------------------------------
  $$("[data-mostrar-clave]").forEach((boton) =>
    boton.addEventListener("click", () => {
      const campo = $(boton.dataset.mostrarClave);
      const visible = campo.type === "text";
      campo.type = visible ? "password" : "text";
      boton.setAttribute("aria-label", visible ? "Mostrar contraseña" : "Ocultar contraseña");
      boton.setAttribute("aria-pressed", String(!visible));
    })
  );

  // Zonas para soltar fotos -----------------------------------------------------------------
  $$(".zona-foto").forEach((zona) => {
    const entrada = $("input[type=file]", zona);
    const vista = $(".vista", zona);
    const nombre = $("[data-nombre-archivo]", zona);
    ["dragenter", "dragover"].forEach((ev) => zona.addEventListener(ev, () => zona.classList.add("arrastrando")));
    ["dragleave", "drop"].forEach((ev) => zona.addEventListener(ev, () => zona.classList.remove("arrastrando")));
    entrada.addEventListener("change", () => {
      const archivos = [...entrada.files];
      if (!archivos.length) return;
      if (vista && archivos[0].type.startsWith("image/")) {
        vista.src = URL.createObjectURL(archivos[0]);
        vista.hidden = false;
      }
      if (nombre) nombre.textContent = archivos.length > 1 ? `${archivos.length} fotos seleccionadas` : archivos[0].name;
      if (zona.dataset.enviarAlElegir !== undefined) zona.closest("form").requestSubmit();
    });
  });

  // Catálogo: búsqueda y filtros ------------------------------------------------------------
  const catalogo = $("#catalogo");
  if (catalogo) {
    const buscar = $("#buscar");
    const chips = $$("[data-filtro]");
    const contador = $("#contador-productos");
    const vacio = $("#sin-resultados");
    let filtro = "todos";
    function aplicar() {
      const q = sinTildes(buscar?.value.trim());
      let visibles = 0;
      $$("[data-producto]", catalogo).forEach((item) => {
        const coincideTexto = sinTildes(item.dataset.buscar).includes(q);
        const coincideFiltro =
          filtro === "todos" ||
          (filtro === "agotados" && item.dataset.agotado === "1") ||
          (filtro === "sin-foto" && item.dataset.sinFoto === "1") ||
          item.dataset.categoria === filtro;
        item.hidden = !(coincideTexto && coincideFiltro);
        visibles += !item.hidden;
      });
      if (contador) contador.textContent = visibles;
      if (vacio) vacio.hidden = visibles > 0;
    }
    buscar?.addEventListener("input", aplicar);
    chips.forEach((chip) =>
      chip.addEventListener("click", () => {
        filtro = chip.dataset.filtro;
        chips.forEach((c) => c.setAttribute("aria-pressed", String(c === chip)));
        aplicar();
      })
    );
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement === document.body) { e.preventDefault(); buscar?.focus(); }
    });
  }

  // Stock: botones + / − y marca de cambios -------------------------------------------------
  const formStock = $("#form-stock");
  if (formStock) {
    const barra = $("#barra-guardar-stock");
    const estado = $("#estado-stock");
    const entradas = $$("input[data-original]", formStock);
    function revisar() {
      let cambios = 0;
      entradas.forEach((entrada) => {
        const fila = entrada.closest(".stock-fila");
        const cambiada = entrada.value !== entrada.dataset.original;
        fila.classList.toggle("cambiada", cambiada);
        cambios += cambiada;
        // Etiqueta de estado al momento, antes de guardar.
        const valor = parseInt(entrada.value, 10);
        const estado = Number.isNaN(valor) ? "" : valor === 0 ? "agotado" : valor <= 2 ? "pocas" : "";
        const caja = $("[data-estado-stock]", fila);
        if (caja && caja.dataset.actual !== estado) {
          caja.dataset.actual = estado;
          caja.innerHTML = estado === "agotado"
            ? '<span class="insignia insignia-peligro latido">Agotado</span>'
            : estado === "pocas" ? '<span class="insignia insignia-aviso">Pocas</span>' : "";
        }
      });
      $("[type=submit]", barra).disabled = cambios === 0;
      estado.textContent = cambios === 0 ? "Sin cambios pendientes" : cambios === 1 ? "1 cambio sin guardar" : `${cambios} cambios sin guardar`;
    }
    formStock.addEventListener("click", (e) => {
      const boton = e.target.closest("[data-paso]");
      if (!boton) return;
      const entrada = $("input", boton.closest(".stepper"));
      const valor = Math.max(0, (parseInt(entrada.value, 10) || 0) + Number(boton.dataset.paso));
      entrada.value = valor;
      revisar();
    });
    formStock.addEventListener("input", revisar);
    // Después del manejador general (que reactiva los botones al terminar cada petición).
    formStock.addEventListener("htmx:afterRequest", () => setTimeout(revisar));
    // Tras guardar con HTMX, los valores actuales pasan a ser los originales.
    formStock.addEventListener("stock-guardado", () => {
      entradas.forEach((e) => (e.dataset.original = e.value));
      revisar();
    });
    document.body.addEventListener("stock-guardado", () => formStock.dispatchEvent(new Event("stock-guardado")));
    revisar();
  }

  // Variantes del producto: agregar y quitar filas ------------------------------------------
  const tablaVariantes = $("#variantes");
  if (tablaVariantes) {
    $("#agregar-variante")?.addEventListener("click", () => {
      const fila = $("#fila-variante").content.cloneNode(true);
      tablaVariantes.tBodies[0].appendChild(fila);
      $$("tr", tablaVariantes.tBodies[0]).at(-1).querySelector("input")?.focus();
    });
    tablaVariantes.addEventListener("click", (e) => {
      if (e.target.closest("[data-quitar-fila]")) e.target.closest("tr").remove();
    });
  }
})();
