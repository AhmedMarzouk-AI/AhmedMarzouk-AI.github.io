/* Motion for the v2 design: reveals and the drifting field.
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
