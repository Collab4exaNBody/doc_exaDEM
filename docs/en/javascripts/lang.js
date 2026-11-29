// Keeps the current page when switching between the English and French versions of the site.
// Both versions have the same page tree: /<base>/en/<page> <-> /<base>/fr/<page>.
document$.subscribe(function () {
  var match = window.location.pathname.match(/^(.*\/)(en|fr)\/(.*)$/);
  if (!match) return;
  document.querySelectorAll(".md-select__link[hreflang]").forEach(function (link) {
    var lang = link.getAttribute("hreflang");
    link.href = match[1] + lang + "/" + match[3] + window.location.hash;
    link.addEventListener("click", function () {
      try { localStorage.setItem("exadem-doc-lang", lang); } catch (e) {}
    });
  });
});
