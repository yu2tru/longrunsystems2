// Menu toggle for narrow screens, and the contact form sent in place.
(function () {
  var btn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.querySelector("span").textContent = open ? "Close" : "Menu";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
        btn.querySelector("span").textContent = "Menu";
        btn.focus();
      }
    });
  }

  var form = document.querySelector("form.form");
  if (form && window.fetch && window.FormData) {
    var status = form.querySelector(".form-note");
    var submit = form.querySelector("button[type=submit]");
    var idle = status ? status.textContent : "";
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      submit.disabled = true;
      submit.textContent = "Sending...";
      status.className = "form-note";
      status.textContent = idle;
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) {
          if (!r.ok) throw new Error("bad status");
          form.reset();
          status.className = "form-note is-ok";
          status.textContent = "Sent. I'll reply within one business day.";
          submit.textContent = "Send message";
          submit.disabled = false;
        })
        .catch(function () {
          status.className = "form-note is-error";
          status.textContent = "That didn't send. Try again, or call (941) 782-7673.";
          submit.textContent = "Send message";
          submit.disabled = false;
        });
    });
  }

  var y = document.getElementById("year");
  if (y) y.textContent = String(new Date().getFullYear());
})();
