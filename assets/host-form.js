/* Partners page "Host a Haps event" form. Sends through the same EmailJS
   template as the About page form, so requests land in Michael's inbox.
   Restaurant, night and note are packed into the template's one message field. */
(function () {
  var form = document.getElementById("hostForm");
  if (!form) return;
  var d = form.dataset, btn = form.querySelector("button"), status = document.getElementById("hostStatus"), loading = null;

  function load() {
    if (window.emailjs) return Promise.resolve();
    if (loading) return loading;
    loading = new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = d.emailjsSrc; s.integrity = d.emailjsSri; s.crossOrigin = "anonymous";
      s.onload = function () { window.emailjs.init({ publicKey: d.emailjsKey }); resolve(); };
      s.onerror = function () { loading = null; reject(new Error("emailjs failed to load")); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function val(n) { return form.elements[n].value.trim(); }

  form.addEventListener("focusin", function () { load().catch(function () {}); }, { once: true });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (val("website")) return; // hidden field: only bots fill it
    btn.disabled = true; btn.textContent = "Sending…"; status.textContent = "";
    load().then(function () {
      return window.emailjs.send(d.emailjsService, d.emailjsTemplate, {
        from_name: val("name"),
        reply_to: val("email"),
        message_type: "Host a Haps event",
        message: "Restaurant: " + val("restaurant") + "\nNight to fill: " + val("night") +
          "\nNote: " + (val("note") || "None") + "\n\nSent from haps.club/partners"
      });
    }).then(function () {
      form.classList.add("done");
      status.textContent = "Got it. Michael will reply by email.";
      if (window.gtag) gtag("event", "generate_lead", { method: "host-form" });
    }).catch(function () {
      // the sending service is down: open the visitor's own email app with the request filled in
      btn.disabled = false; btn.textContent = "Send request";
      status.textContent = "One more step: press send in the email that just opened. No email? Write to michael@haps.club.";
      location.href = "mailto:michael@haps.club?subject=" + encodeURIComponent("Host a Haps event: " + val("restaurant")) +
        "&body=" + encodeURIComponent("Restaurant: " + val("restaurant") + "\nName: " + val("name") + "\nEmail: " + val("email") +
        "\nNight to fill: " + val("night") + "\nNote: " + (val("note") || "None"));
    });
  });
})();
