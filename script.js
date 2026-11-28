(function () {
  document.getElementById("year").textContent = new Date().getFullYear();

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  // Scroll position: with restoration set to manual (see <head>), a reload
  // opens at the top. Back and forward still return to where you were: the
  // position is saved when you leave and put back only for a back_forward
  // navigation that reloaded the page. A page restored from bfcache is
  // already where you left it and is not touched.
  var scrollKey = "scroll:" + location.pathname;
  var navEntry = window.performance && performance.getEntriesByType ? performance.getEntriesByType("navigation")[0] : null;
  try {
    if (navEntry && navEntry.type === "back_forward" && !location.hash) {
      var saved = parseInt(sessionStorage.getItem(scrollKey), 10);
      if (saved > 0) window.scrollTo(0, saved);
    }
  } catch (e) {}
  window.addEventListener("pagehide", function () {
    try { sessionStorage.setItem(scrollKey, String(Math.round(window.pageYOffset))); } catch (e) {}
  });

  // Where a section should land: just below the fixed header.
  var landingY = function (target) {
    var bar = document.querySelector(".site-header");
    var y = target.getBoundingClientRect().top + window.pageYOffset - (bar ? bar.offsetHeight : 0) - 16;
    return Math.max(0, Math.min(y, document.documentElement.scrollHeight - window.innerHeight));
  };
  // One requestAnimationFrame loop, ease-in-out over 800ms. Any wheel, touch,
  // or key press hands control back to the reader. Reduced motion: jump.
  var scrollRun = 0;
  var smoothScrollTo = function (y) {
    var run = ++scrollRun;
    if (reduceMotion.matches) { window.scrollTo(0, y); return; }
    var from = window.pageYOffset, dist = y - from, start = null, duration = 800;
    if (Math.abs(dist) < 2) return;
    var ease = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
    var step = function (now) {
      if (run !== scrollRun) return;
      if (start === null) start = now;
      var t = Math.min(1, (now - start) / duration);
      window.scrollTo(0, from + dist * ease(t));
      if (t < 1) window.requestAnimationFrame(step);
    };
    window.requestAnimationFrame(step);
  };
  ["wheel", "touchstart", "keydown"].forEach(function (type) {
    window.addEventListener(type, function () { scrollRun++; }, { passive: true });
  });

  // In-page links scroll without adding "#section" to the address bar.
  // Arriving with a hash (a link like "../#contact" from another page):
  // go straight to that section, then tidy the hash off the URL.
  if (location.hash) {
    var arrival = document.getElementById(location.hash.slice(1));
    history.replaceState(null, "", location.pathname + location.search);
    if (arrival) window.scrollTo(0, landingY(arrival));
  }
  document.addEventListener("click", function (event) {
    var link = event.target.closest("a");
    if (!link || link.classList.contains("skip-link")) return;
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    var href = link.getAttribute("href");
    if (href === "#") { event.preventDefault(); return; } // placeholder links
    if (href === "./") {
      event.preventDefault();
      smoothScrollTo(0);
      return;
    }
    if (!href || href.charAt(0) !== "#") return;
    var target = document.getElementById(href.slice(1));
    if (!target) return;
    event.preventDefault();
    smoothScrollTo(landingY(target));
    target.setAttribute("tabindex", "-1");
    target.focus({ preventScroll: true });
  });

  // Mobile menu: a toggle that turns into an X, and a drawer from the right
  // listing the same links as the desktop nav.
  var header = document.querySelector(".site-header");
  var navLinks = document.querySelectorAll(".site-nav a");
  if (header && navLinks.length) {
    var toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "menu-toggle";
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-controls", "mobile-menu");
    toggle.setAttribute("aria-label", "Open menu");
    toggle.innerHTML = '<span class="bar"></span><span class="bar"></span><span class="bar"></span>';
    header.querySelector(".container").appendChild(toggle);

    var drawer = document.createElement("nav");
    drawer.id = "mobile-menu";
    drawer.className = "drawer";
    drawer.setAttribute("aria-label", "Menu");
    var list = document.createElement("ul");
    list.setAttribute("role", "list");
    var last = navLinks[navLinks.length - 1];
    navLinks.forEach(function (link) {
      if (link === last) return;
      var item = document.createElement("li");
      var copy = link.cloneNode(true);
      copy.className = "drawer-link";
      item.appendChild(copy);
      list.appendChild(item);
    });
    drawer.appendChild(list);
    var cta = last.cloneNode(true); // "Get in touch" becomes a full-width button
    cta.className = "btn";
    drawer.appendChild(cta);

    var backdrop = document.createElement("div");
    backdrop.className = "drawer-backdrop";
    header.after(backdrop, drawer);
    drawer.inert = true;

    // While open, no drag or wheel anywhere moves the page; the drawer still
    // scrolls if its links ever overflow it (overscroll-behavior keeps that
    // from chaining to the page). Listening only while open keeps normal
    // scrolling passive and fast.
    var holdScroll = function (event) {
      if (drawer.contains(event.target) && drawer.scrollHeight > drawer.clientHeight + 1) return;
      event.preventDefault();
    };
    var setOpen = function (open) {
      var method = open ? "addEventListener" : "removeEventListener";
      document[method]("touchmove", holdScroll, { passive: false });
      document[method]("wheel", holdScroll, { passive: false });
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      drawer.classList.toggle("is-open", open);
      backdrop.classList.toggle("is-open", open);
      document.documentElement.classList.toggle("menu-open", open);
      drawer.inert = !open;
      // Opening moves nothing: no focus change, no scrolling, no change to
      // overflow or position anywhere (see .menu-open in styles.css).
      if (!open && drawer.contains(document.activeElement)) toggle.focus({ preventScroll: true });
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    backdrop.addEventListener("click", function () { setOpen(false); });
    drawer.addEventListener("click", function (event) {
      if (event.target.closest("a")) setOpen(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && drawer.classList.contains("is-open")) setOpen(false);
    });
    window.matchMedia("(min-width: 1020px)").addEventListener("change", function (mq) {
      if (mq.matches) setOpen(false);
    });
  }

  // Accordion
  var triggers = document.querySelectorAll(".accordion-trigger");
  triggers.forEach(function (trigger) {
    var panel = document.getElementById(trigger.getAttribute("aria-controls"));
    panel.setAttribute("inert", "");
    trigger.addEventListener("click", function () {
      var open = trigger.getAttribute("aria-expanded") === "true";
      trigger.setAttribute("aria-expanded", String(!open));
      panel.setAttribute("data-open", String(!open));
      if (open) panel.setAttribute("inert", "");
      else panel.removeAttribute("inert");
    });
  });

  // Contact form: send in the background and confirm in place.
  // Without JS, the form still posts to Formspree normally.
  var form = document.querySelector(".form");
  var status = document.getElementById("form-status");
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var button = form.querySelector('button[type="submit"]');
    button.disabled = true;
    status.className = "form-note";
    status.textContent = "Sending...";
    fetch(form.action, {
      method: "POST",
      body: new FormData(form),
      headers: { Accept: "application/json" }
    }).then(function (response) {
      if (!response.ok) throw new Error(response.status);
      form.reset();
      status.className = "form-note is-sent";
      status.textContent = "Thanks. I'll be in touch within one business day.";
    }).catch(function () {
      status.className = "form-note is-error";
      status.textContent = "That didn't go through. Try again, or call or email me directly.";
    }).then(function () {
      button.disabled = false;
    });
  });

  // Home livery stripe: sticks under the header, slims once stuck, and marks
  // the service you are reading. Each mark lands a little before its section
  // reaches the top, so the next name changes as you arrive, not after.
  var livery = document.querySelector(".livery--home");
  if (livery && "IntersectionObserver" in window) {
    var sentinel = document.createElement("div");
    sentinel.setAttribute("aria-hidden", "true");
    livery.before(sentinel);
    new IntersectionObserver(function (entries) {
      livery.classList.toggle("is-stuck", !entries[0].isIntersecting && entries[0].boundingClientRect.top < 0);
    }, { rootMargin: "-" + ((header ? header.offsetHeight : 0) + 1) + "px 0px 0px 0px" }).observe(sentinel);
    var marks = Array.prototype.slice.call(livery.querySelectorAll('.livery-list a[href^="#"]'));
    var current = null;
    var mark = function (link) {
      if (link === current) return;
      if (current) current.removeAttribute("aria-current");
      if (link) {
        link.setAttribute("aria-current", "location");
        // the new name is lettered in, left to right (no animation under reduced motion)
        link.classList.remove("is-arriving");
        void link.offsetWidth;
        link.classList.add("is-arriving");
      }
      current = link;
    };
    var live = {};
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) { live[entry.target.id] = entry.isIntersecting; });
      mark(marks.filter(function (a) { return live[a.getAttribute("href").slice(1)]; })[0] || null);
    }, { rootMargin: "-20% 0px -60% 0px" });
    marks.forEach(function (a) {
      var section = document.getElementById(a.getAttribute("href").slice(1));
      if (section) spy.observe(section);
    });
  }
})();
