/* Gil Pool Service - small, dependency free. Nothing here is required to read
   the page: every business fact renders in raw HTML so crawlers and AI agents
   get the content without executing script. */
(function () {
  "use strict";

  // Mobile nav
  var burger = document.getElementById("burger");
  var nav = document.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        nav.classList.remove("open");
        burger.setAttribute("aria-expanded", "false");
      }
    });
  }

  // Footer year
  var yr = document.getElementById("yr");
  if (yr) { yr.textContent = new Date().getFullYear(); }

  // Quote form. No backend on GitHub Pages, so it opens a prefilled email.
  // Swap this for Formspree, Netlify Forms or a Zapier webhook when ready.
  var form = document.getElementById("quoteForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var get = function (k) { return (d.get(k) || "").toString().trim(); };
      var lines = [
        "Name: " + get("name"),
        "Phone: " + get("phone"),
        "Email: " + get("email"),
        "Service address: " + get("address"),
        "City: " + get("city"),
        "Service needed: " + get("service"),
        "Pool type: " + get("pooltype"),
        "",
        get("message")
      ].join("\n");
      var subject = "Quote request from " + (get("name") || "the website");
      window.location.href = "mailto:gilpoolservice@gmail.com?subject=" +
        encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines);
      var msg = document.getElementById("formMsg");
      if (msg) {
        msg.textContent = "Opening your email app with the details filled in. " +
          "If nothing opens, call or text (407) 687-6710 instead.";
        msg.hidden = false;
      }
    });
  }

  // CTA hooks. Wire these to GA4 or Google Ads conversions later.
  document.addEventListener("click", function (e) {
    var el = e.target.closest("[data-cta]");
    if (!el) { return; }
    if (typeof window.gtag === "function") {
      window.gtag("event", "cta_click", { cta: el.getAttribute("data-cta") });
    }
  });
})();
