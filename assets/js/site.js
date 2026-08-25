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

  /* ------------------------------------------------------------------
     Quote form -> Avolv lead inbox.
     Same public endpoint and payload shape Keep It Clean and Pool Guy
     Piscineiro use. Tenant slug must match Team.slug in the Avolv DB
     exactly: gil-pool-service
  ------------------------------------------------------------------ */
  var AVOLV_ENDPOINT =
    "https://api.avolv.ai/api/marketing/lead-ingestion?business=gil-pool-service";
  var AVOLV_SOURCE = "gil-pool-service-website";
  var PHONE_DISPLAY = "(407) 687-6710";

  var form = document.getElementById("quoteForm");
  if (form) {
    var btn = document.getElementById("quoteSubmit");
    var msg = document.getElementById("formMsg");

    var say = function (text, isError) {
      if (!msg) { return; }
      msg.textContent = text;
      msg.hidden = false;
      msg.className = isError ? "form-note form-err" : "form-note";
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();

      var d = new FormData(form);
      var get = function (k) { return (d.get(k) || "").toString().trim(); };

      // Honeypot. Bots fill hidden fields; people do not.
      if (get("website")) { return; }

      var name = get("name");
      var phone = get("phone");
      if (!name || !phone) {
        say("Please give us at least a name and a phone number.", true);
        return;
      }

      // Build the notes body from the fields Avolv does not have columns for.
      var notes = "";
      if (get("service")) { notes += "Service needed: " + get("service") + "\n"; }
      if (get("pooltype")) { notes += "Pool type: " + get("pooltype") + "\n"; }
      if (get("message")) { notes += "\n" + get("message"); }

      var propertyAddress = [get("address"), get("city")]
        .filter(Boolean).join(", ");

      var payload = {
        name: name,
        email: get("email"),
        phone: phone,
        source: AVOLV_SOURCE,
        notes: notes.trim(),
        metadata: {
          source: AVOLV_SOURCE,
          business: "gil-pool-service",
          serviceType: get("service"),
          propertyAddress: propertyAddress
        }
      };

      if (btn) { btn.disabled = true; btn.textContent = "Sending..."; }
      say("Sending your details...", false);

      fetch(AVOLV_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      }).then(function (res) {
        if (res.ok) {
          if (typeof window.gtag === "function") {
            window.gtag("event", "generate_lead", { source: AVOLV_SOURCE });
          }
          window.location.href = "/thank-you/";
          return;
        }
        throw new Error("HTTP " + res.status);
      }).catch(function () {
        if (btn) { btn.disabled = false; btn.textContent = "Send my details"; }
        say("That did not go through. Call or text " + PHONE_DISPLAY +
            " and we will take the details over the phone.", true);
      });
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
