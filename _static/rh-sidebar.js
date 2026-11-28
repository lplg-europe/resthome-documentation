/* Keeps the navigation column where the reader expects to find it.
 *
 * The column is a scrollable div of its own, and Chrome restores the scroll
 * offset of such a div when you come back to a page. Leaving a deep page for
 * the home page — which has no entry in the tree — therefore left the column
 * opened in the middle of another group, far from its first item.
 *
 * Rule applied here: no page of the tree is current => back to the top;
 * a page is current but out of sight => bring it into view, moving the column
 * alone (never the document, which `scrollIntoView` would also scroll). */
(function () {
  "use strict";

  var WRAP = ".md-sidebar--primary .md-sidebar__scrollwrap";

  function place() {
    var wrap = document.querySelector(WRAP);
    if (!wrap || wrap.scrollHeight <= wrap.clientHeight) {
      return;
    }
    /* The theme marks several copies of the current page: the one in the tree,
       and the one it inserts to host the page summary. Only the drawn one has
       a box — the others would give an empty rectangle. */
    var current = null;
    var marked = wrap.querySelectorAll(".md-nav__link--active");
    for (var i = 0; i < marked.length; i++) {
      if (marked[i].getBoundingClientRect().height > 0) {
        current = marked[i];
        break;
      }
    }
    if (!current) {
      wrap.scrollTop = 0;
      return;
    }
    var link = current.getBoundingClientRect();
    var frame = wrap.getBoundingClientRect();
    if (link.top >= frame.top && link.bottom <= frame.bottom) {
      return;
    }
    wrap.scrollTop += link.top - frame.top - (frame.height - link.height) / 2;
  }

  /* Pages of a country space shelved in the applications (Katz under Care,
   * eFact under Billing): each entry gets `rh-navc-<country>`, hidden for
   * another country by the style _ext/countries.py emits, and the outermost
   * one a small flag (`rh-navc-flag`). The country's own group (overview, FAQ,
   * glossary) is marked whole and needs no flag. Runs before rh-country.js
   * (loaded after this file), which reveals the column once filtered. */
  function markCountries() {
    var nav = document.querySelector(".md-sidebar--primary .md-nav--primary");
    var menu = document.getElementById("rh-cs");
    if (!nav || !menu || nav.querySelector(".rh-navc")) {
      return;
    }
    var spaces = [];
    var tmp = document.createElement("div");
    tmp.innerHTML = menu.innerHTML;
    Array.prototype.forEach.call(tmp.querySelectorAll("a[data-space]"), function (a) {
      spaces.push({ code: a.getAttribute("data-country"), part: "/" + a.getAttribute("data-space") + "/" });
    });
    if (!spaces.length) {
      return;
    }
    var links = nav.querySelectorAll("a.md-nav__link[href]");
    Array.prototype.forEach.call(links, function (a) {
      var href = a.getAttribute("href");
      // "#" is the open page itself; "#section" is its table of contents.
      if (href.charAt(0) === "#" && href.length > 1) { return; }
      var p = new URL(href, location.href).pathname;
      for (var i = 0; i < spaces.length; i++) {
        if (p.indexOf(spaces[i].part) < 0) { continue; }
        var item = a.closest(".md-nav__item");
        if (!item) { return; }
        var outer = item.parentNode.closest(".rh-navc");
        item.classList.add("rh-navc", "rh-navc-" + spaces[i].code);
        if (!outer) { item.classList.add("rh-navc-flag"); }
        return;
      }
    });
    // The country's own group: every entry belongs to it.
    var groups = nav.querySelectorAll(":scope > .md-nav__list > .md-nav__item--section");
    Array.prototype.forEach.call(groups, function (g) {
      var items = g.querySelectorAll(":scope > nav > .md-nav__list > .md-nav__item");
      if (!items.length) { return; }
      var code = null;
      for (var k = 0; k < items.length; k++) {
        var m = /(?:^|\s)rh-navc-([a-z]{2})(?:\s|$)/.exec(items[k].className);
        if (!m || (code && m[1] !== code)) { return; }
        code = m[1];
      }
      g.classList.add("rh-navc", "rh-navc-" + code);
      Array.prototype.forEach.call(g.querySelectorAll(".rh-navc-flag"), function (x) {
        x.classList.remove("rh-navc-flag");
      });
    });
  }

  /* Twice: once as soon as the tree exists, once after the browser has had
     its say — the restored offset is applied after `load`. */
  function schedule() {
    markCountries();
    place();
    requestAnimationFrame(place);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", schedule);
  } else {
    schedule();
  }
  window.addEventListener("load", schedule);
  window.addEventListener("pageshow", schedule);
})();
