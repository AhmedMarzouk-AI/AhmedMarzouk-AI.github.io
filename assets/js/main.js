/* Ahmed Marzouk — portfolio site. Two jobs: the theme switch, and one honest
   live number pulled from the GitHub API. Everything else is static HTML. */
(function () {
  "use strict";

  /* ---------- theme ---------- */
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");
  var media = window.matchMedia("(prefers-color-scheme: dark)");

  function effective() {
    var set = root.getAttribute("data-theme");
    if (set === "dark" || set === "light") return set;
    return media.matches ? "dark" : "light";
  }

  function paint() {
    if (!toggle) return;
    var dark = effective() === "dark";
    toggle.setAttribute("aria-pressed", String(dark));
    var label = dark
      ? toggle.getAttribute("data-label-light") || "Switch to light theme"
      : toggle.getAttribute("data-label-dark") || "Switch to dark theme";
    toggle.setAttribute("aria-label", label);
  }

  if (toggle) {
    paint();
    toggle.addEventListener("click", function () {
      var next = effective() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {}
      paint();
    });
    media.addEventListener("change", paint);
  }

  /* ---------- live GitHub stat ---------- */
  var stat = document.querySelector("[data-ghstat]");
  var statText = document.querySelector("[data-ghstat-text]");
  if (!stat || !statText) return;

  var user = stat.getAttribute("data-ghstat") || "AhmedMarzouk-AI";
  var tplRepos = stat.getAttribute("data-repos") || "{n} public repos";
  var tplUpdated = stat.getAttribute("data-updated") || "last push {date}";
  var locale = document.documentElement.lang || "en";
  if (locale.indexOf("ar") === 0) locale = "ar-EG-u-nu-latn";

  function fmt(iso) {
    try {
      return new Intl.DateTimeFormat(locale, { month: "short", year: "numeric" }).format(
        new Date(iso)
      );
    } catch (e) {
      return "";
    }
  }

  if (!("fetch" in window)) return;
  var ctrl = "AbortController" in window ? new AbortController() : null;
  var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 6000) : null;

  fetch("https://api.github.com/users/" + user + "/repos?per_page=100&sort=pushed", {
    signal: ctrl ? ctrl.signal : undefined,
    headers: { Accept: "application/vnd.github+json" }
  })
    .then(function (r) {
      if (!r.ok) throw new Error("http " + r.status);
      return r.json();
    })
    .then(function (repos) {
      if (!Array.isArray(repos) || !repos.length) return;
      var own = repos.filter(function (r) { return !r.fork; });
      var latest = own.reduce(function (a, b) {
        return new Date(b.pushed_at) > new Date(a.pushed_at) ? b : a;
      });
      var parts = [
        tplRepos.replace("{n}", own.length),
        tplUpdated.replace("{date}", fmt(latest.pushed_at))
      ];
      statText.textContent = parts.join(" · ");
      stat.setAttribute("data-state", "live");
    })
    .catch(function () {
      /* Leave the static fallback text. A failed fetch is not a page error. */
    })
    .then(function () {
      if (timer) clearTimeout(timer);
    });
})();
