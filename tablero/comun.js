// Lo que comparten tablero.html (kanban), tablero-retro.html (el pueblo) y practica.html.
// Cada página lo carga con <script src="comun.js"> antes de su propio script, así que también
// anda abriendo el kanban con doble clic. Si cambiás algo acá, cambia en las tres a la vez:
// por eso existe este archivo. tests/test_comun.py controla que ninguna página vuelva a copiarlo.
(function () {
  "use strict";

  var PRIORIDAD = { alta: 0, media: 1, baja: 2 };

  // Escapa texto para meterlo en HTML.
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  // Fecha local en AAAA-MM-DD.
  function iso(d) {
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }
  function hoyISO() { return iso(new Date()); }

  // "AAAA-MM-DD..." a Date local (medianoche), o null si no es una fecha.
  function aFecha(s) {
    if (!s || !/^\d{4}-\d{2}-\d{2}/.test(s)) return null;
    var p = s.slice(0, 10).split("-");
    return new Date(+p[0], +p[1] - 1, +p[2]);
  }
  function diasEntre(isoA, isoB) {
    var a = aFecha(isoA), b = aFecha(isoB);
    if (!a || !b) return null;
    return Math.round((b - a) / 86400000);
  }

  // 0 alta, 1 media, 2 baja. Sin prioridad o con una desconocida, cuenta como media.
  function prioridad(a) { return PRIORIDAD[a && a.prioridad] != null ? PRIORIDAD[a.prioridad] : 1; }

  // El orden de «qué hago primero», igual en el kanban y en el pueblo: primero la fecha
  // (lo vencido y lo de hoy arriba, lo que no tiene fecha al final) y, a igual fecha, la prioridad.
  // Devuelve una lista nueva: no toca la que recibe.
  function ordenarAcciones(lista) {
    return lista.slice().sort(function (a, b) {
      var fa = a.fecha || "9999", fb = b.fecha || "9999";
      if (fa !== fb) return fa < fb ? -1 : 1;
      return prioridad(a) - prioridad(b);
    });
  }

  // Una acción de entrevista: su pedido empieza con /preparar-entrevista o su texto con
  // «Preparar la entrevista» o «Preparar la charla».
  function esEntrevista(a) {
    return /^\/preparar-entrevista\b/.test(((a && a.pedido) || "").trim()) || /^prepar\w*\s+(la\s+)?(entrevista|charla)/i.test((a && a.texto) || "");
  }

  window.COMUN = {
    PRIORIDAD: PRIORIDAD,
    esc: esc,
    iso: iso,
    hoyISO: hoyISO,
    aFecha: aFecha,
    diasEntre: diasEntre,
    prioridad: prioridad,
    ordenarAcciones: ordenarAcciones,
    esEntrevista: esEntrevista
  };
})();
