/* A click on a picture shows it as large as the window allows.
 *
 * The text column is narrow, and an annotated screen loses its small print in
 * it. Esc, a second click or the cross closes. Icons, drawings (SVG) and
 * pictures that already are a link are left alone. */
(function () {
  "use strict";

  var PICTURE = '.md-content .md-typeset img:not(.twemoji):not(.emojione):not([src$=".svg"])';
  var CLOSE = { fr: "Fermer", nl: "Sluiten", en: "Close" };
  var dialog = null;

  function build() {
    var lang = (document.documentElement.lang || "en").slice(0, 2);
    dialog = document.createElement("dialog");
    dialog.className = "rh-zoom";
    dialog.innerHTML = '<button type="button" class="rh-zoom__close">×</button><img>';
    dialog.firstChild.setAttribute("aria-label", CLOSE[lang] || CLOSE.en);
    dialog.addEventListener("click", function () { dialog.close(); });
    document.body.appendChild(dialog);
  }

  function open(img) {
    if (!dialog) {
      build();
    }
    var big = dialog.querySelector("img");
    big.src = img.currentSrc || img.src;
    big.alt = img.alt;
    dialog.showModal();
    dialog.scrollTo(0, 0);
  }

  function pictures() {
    return Array.prototype.filter.call(document.querySelectorAll(PICTURE), function (img) {
      return !img.closest("a");
    });
  }

  function start() {
    pictures().forEach(function (img) {
      img.classList.add("rh-zoomable");
      img.tabIndex = 0;
      img.setAttribute("role", "button");
      img.addEventListener("click", function () { open(img); });
      img.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          open(img);
        }
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
