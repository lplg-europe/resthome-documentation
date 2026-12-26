/* Rendu des diagrammes mermaid — fait ici, pas par le thème.
 *
 * sphinx-immaterial repère les <pre class="mermaid">, retire la classe, crée
 * un conteneur… et le laisse VIDE : son appel de rendu n'aboutit pas avec le
 * bundle mermaid qu'il livre lui-même (reproduit le 04/09/2026 sur toutes les
 * pages à diagramme). Avant cela, `sphinxcontrib.mermaid` chargeait mermaid
 * depuis un CDN et le thème échouait sur « Invalid script » : le diagramme
 * s'affichait en texte brut.
 *
 * On garde donc la main : nos blocs portent la classe `rh-mermaid`, que le
 * thème ignore, et ce script les rend avec le bundle servi depuis `_static`.
 * Aucun CDN : la doc se construit et se lit hors ligne.
 */
(function () {
  "use strict";

  var blocks = document.querySelectorAll(".rh-mermaid pre");
  if (!blocks.length) {
    return;
  }

  // Le chemin du bundle se déduit de CE script : les pages vivent à des
  // profondeurs différentes, un chemin relatif écrit en dur casserait sur la
  // moitié d'entre elles.
  var self = document.querySelector('script[src*="rh-mermaid.js"]');
  var src = self ? self.src.replace(/rh-mermaid\.js.*$/, "mermaid/mermaid.min.js")
                 : "_static/mermaid/mermaid.min.js";

  function isDark() {
    return document.body.getAttribute("data-md-color-scheme") === "slate";
  }

  // Les couleurs de la charte (_static/resthome-brand.css), pas le violet par
  // défaut de mermaid.
  function theme(dark) {
    var c = dark
      ? { fill: "#13224a", line: "#5b84ff", text: "#eef2fb", arrow: "#b8c3dc", page: "#0a1430" }
      : { fill: "#F4F8FF", line: "#8FB0FF", text: "#0B1F4D", arrow: "#4A5568", page: "#ffffff" };
    return {
      darkMode: dark,
      fontFamily: 'Karla, "Helvetica Neue", Arial, sans-serif',
      fontSize: "15px",
      background: c.page,
      primaryColor: c.fill, primaryBorderColor: c.line, primaryTextColor: c.text,
      secondaryColor: c.fill, secondaryBorderColor: c.line, secondaryTextColor: c.text,
      tertiaryColor: c.page, tertiaryBorderColor: c.line, tertiaryTextColor: c.text,
      lineColor: c.arrow, textColor: c.text, edgeLabelBackground: c.page,
      pie1: "#0F43FF", pie2: "#8FB0FF", pie3: "#16C5D4", pie4: "#0B1F4D",
      pie5: "#DBE6FB", pie6: "#4A5568",
      pieTitleTextColor: c.text, pieLegendTextColor: c.text, pieSectionTextColor: "#ffffff",
      pieStrokeColor: c.page, pieOuterStrokeColor: c.line, pieOpacity: "1",
    };
  }

  var diagrams = Array.prototype.map.call(blocks, function (pre) {
    return { code: pre.textContent, node: pre.closest(".rh-mermaid") || pre };
  });
  var turn = 0;

  function render() {
    var now = ++turn;
    window.mermaid.initialize({
      startOnLoad: false,
      theme: "base",
      themeVariables: theme(isDark()),
      flowchart: { useMaxWidth: true },
      securityLevel: "strict",
    });
    diagrams.forEach(function (diagram, index) {
      window.mermaid
        .render("rh-mermaid-" + index + "-" + now, diagram.code)
        .then(function (result) {
          if (now !== turn) { return; }        // le mode a changé entre-temps
          var figure = document.createElement("div");
          figure.className = "rh-mermaid-diagram";
          figure.innerHTML = result.svg;
          // Sur un téléphone, un schéma large défile dans son cadre plutôt que
          // de rétrécir sous la taille lisible.
          var svg = figure.querySelector("svg");
          if (svg && svg.viewBox.baseVal) {
            svg.style.minWidth = Math.round(svg.viewBox.baseVal.width * 0.7) + "px";
          }
          diagram.node.replaceWith(figure);
          diagram.node = figure;
        })
        .catch(function (error) {
          // Le bloc source reste affiché : un diagramme illisible vaut mieux
          // qu'un cadre vide, et l'erreur dit laquelle des sources est fautive.
          console.error("mermaid: diagramme non rendu", error);
        });
    });
  }

  // mermaid mesure les libellés : la police doit être là avant lui. Et la
  // bascule clair / sombre redessine, sinon le schéma garde l'autre mode.
  function start() {
    var ready = document.fonts && document.fonts.load
      ? document.fonts.load("15px Karla").catch(function () {}) : Promise.resolve();
    ready.then(render);
    new MutationObserver(render).observe(document.body, {
      attributes: true, attributeFilter: ["data-md-color-scheme"],
    });
  }

  var script = document.createElement("script");
  script.src = src;
  script.onload = start;
  script.onerror = function () {
    console.error("mermaid: bundle introuvable —", src);
  };
  document.head.appendChild(script);
})();
