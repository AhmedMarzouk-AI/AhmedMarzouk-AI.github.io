/* Motion for the v2 design: reveals, counters, the drifting field.
   Everything is opt-in through data attributes and off under
   prefers-reduced-motion. No layout is changed by any of it. */

(function () {
  "use strict";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- reveals ---------- */

  var revealables = document.querySelectorAll(".reveal");
  /* a safety net: if the observer never fires, the content shows anyway */
  setTimeout(function () {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  }, 2500);
  if (reduce || !("IntersectionObserver" in window)) {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var revealer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        revealer.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
    revealables.forEach(function (el) { revealer.observe(el); });
  }

  /* ---------- counters ----------
     A counter keeps the exact string it is given: the suffix and the
     decimals come from the source number, never from the animation. */

  function parseValue(text) {
    var m = String(text).match(/^(\d[\d,]*)(\.\d+)?(.*)$/);
    if (!m) return null;
    var intPart = m[1].replace(/,/g, "");
    var decimals = m[2] ? m[2].length - 1 : 0;
    var suffix = m[3] || "";
    var target = parseFloat(intPart + (m[2] || ""));
    if (!isFinite(target)) return null;
    var grouped = m[1].indexOf(",") !== -1;
    return { target: target, decimals: decimals, suffix: suffix, grouped: grouped };
  }

  function format(value, spec) {
    var out = value.toFixed(spec.decimals);
    if (spec.grouped) {
      var parts = out.split(".");
      parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",");
      out = parts.join(".");
    }
    return out + spec.suffix;
  }

  function runCounter(el) {
    var spec = parseValue(el.getAttribute("data-count"));
    if (!spec) return;
    var finalText = el.getAttribute("data-count");
    if (reduce) { el.textContent = finalText; return; }
    var duration = 1400;
    var start = null;
    /* whatever the frame timing does, the number ends up right */
    setTimeout(function () { el.textContent = finalText; }, duration + 700);
    function step(now) {
      if (start === null) start = now;
      var t = Math.min((now - start) / duration, 1);
      var eased = 1 - Math.pow(1 - t, 3);
      el.textContent = t < 1 ? format(spec.target * eased, spec) : finalText;
      if (t < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  var counters = document.querySelectorAll("[data-count]");
  /* the final number is written first, so the page is right even if the
     animation never runs; the animation only replaces it when it can */
  counters.forEach(function (el) { el.textContent = el.getAttribute("data-count"); });
  if (!reduce && "IntersectionObserver" in window && !document.documentElement.hasAttribute("data-static")) {
    var counter = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        runCounter(entry.target);
        counter.unobserve(entry.target);
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { counter.observe(el); });
  }

  /* ---------- the field drifts, slowly, on transform only ---------- */

  var field = document.querySelector(".field");
  if (field && !reduce) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var y = window.scrollY || window.pageYOffset;
        field.style.transform = "translate3d(0," + Math.round(y * -0.06) + "px,0) scale(1.04)";
        ticking = false;
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
})();
