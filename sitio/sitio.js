// Mejoras sin las que el sitio funciona: copiar al portapapeles, abrir un libro en su sitio y mover las capas.
(function () {
  var quieto = function () { return matchMedia("(prefers-reduced-motion: reduce)").matches; };

  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-copiar]");
    if (b) {
      var fuente = document.getElementById(b.getAttribute("data-copiar"));
      var texto = "value" in fuente ? fuente.value : fuente.textContent.replace(/\s+/g, " ").trim();
      var dicho = b.querySelector(".t") || b;
      var hecho = function () { dicho.textContent = "Copiado"; b.setAttribute("data-hecho", ""); };
      var viejo = function () {
        var r = document.createRange(); r.selectNodeContents(fuente);
        var s = getSelection(); s.removeAllRanges(); s.addRange(r);
        if ("select" in fuente) fuente.select();
        document.execCommand("copy"); hecho();
      };
      if (navigator.clipboard) navigator.clipboard.writeText(texto).then(hecho, viejo); else viejo();
      return;
    }
    var tela = ev.target.closest("[data-libro]");
    if (tela) { ev.preventDefault(); abrir(tela.getAttribute("data-libro")); return; }
    if (ev.target.closest("[data-cerrar]")) cerrar();
  });

  function libros() { return Array.prototype.slice.call(document.querySelectorAll(".libro[data-skill]")); }

  function levantar(l) {
    var escena = l.querySelector(".escena");
    if (!escena) return;
    escena.classList.add("cerrada");
    void escena.offsetWidth;
    requestAnimationFrame(function () { escena.classList.remove("cerrada"); });
  }

  function abrir(skill) {
    libros().forEach(function (l) { l.hidden = l.getAttribute("data-skill") !== skill; });
    Array.prototype.forEach.call(document.querySelectorAll("[data-libro]"), function (t) {
      t.setAttribute("aria-expanded", String(t.getAttribute("data-libro") === skill));
    });
    var l = document.querySelector('.libro[data-skill="' + skill + '"]');
    levantar(l);
    l.scrollIntoView({ behavior: quieto() ? "auto" : "smooth", block: "start" });
  }

  function cerrar() {
    var abierto = libros().filter(function (l) { return !l.hidden; })[0];
    libros().forEach(function (l) { l.hidden = true; });
    var tela = null;
    Array.prototype.forEach.call(document.querySelectorAll("[data-libro]"), function (t) {
      if (abierto && t.getAttribute("data-libro") === abierto.getAttribute("data-skill")) tela = t;
      t.setAttribute("aria-expanded", "false");
    });
    if (tela) tela.focus();
  }

  // Las capas siguen al dedo: cada una se mueve más que la de atrás.
  Array.prototype.forEach.call(document.querySelectorAll(".escena"), function (e) {
    var activo = false;
    var poner = function (ev) {
      var r = e.getBoundingClientRect();
      var x = ((ev.clientX - r.left) / r.width) * 2 - 1;
      e.style.setProperty("--x", String(Math.max(-1, Math.min(1, x)) * -1));
    };
    e.addEventListener("pointerdown", function (ev) { activo = true; e.classList.add("mueve"); poner(ev); });
    e.addEventListener("pointermove", function (ev) { if (activo || ev.pointerType === "mouse") poner(ev); });
    var soltar = function () { activo = false; e.classList.remove("mueve"); };
    e.addEventListener("pointerup", soltar);
    e.addEventListener("pointercancel", soltar);
  });

  // Una ficha abre con el jardín cerrado y lo levanta al cargar.
  Array.prototype.forEach.call(document.querySelectorAll(".libro[data-abre]"), levantar);

  // Un enlace a una norma (#IMP-12) abre su fila.
  var norma = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (norma && norma.tagName === "DETAILS") norma.open = true;
  addEventListener("hashchange", function () {
    var n = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (n && n.tagName === "DETAILS") n.open = true;
  });
})();
