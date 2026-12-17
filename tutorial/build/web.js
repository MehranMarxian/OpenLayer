// Companion HTML behaviour. Everything stays in this browser (localStorage);
// nothing is sent anywhere.
(function () {
  "use strict";
  var KEY = "layer-by-layer:openlayer-v0.50.0-beta";
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (_e) { state = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (_e) { /* private mode: keep in memory */ } }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function byName(n) { return document.querySelector('[data-name="' + n + '"]'); }

  // ---- scale the A4 pages to the available width
  function fit() {
    var book = document.querySelector(".book");
    var probe = document.querySelector(".page");
    if (!book || !probe) return;
    document.documentElement.style.setProperty("--z", "1");
    var natural = probe.getBoundingClientRect().width;
    var avail = book.clientWidth - 32;
    var z = Math.min(1.35, Math.max(0.3, avail / natural));
    document.documentElement.style.setProperty("--z", z.toFixed(3));
  }
  window.addEventListener("resize", fit);

  // ---- restore fields and keep them saved
  var toastTimer;
  function toast(msg) {
    var t = document.getElementById("toast");
    t.textContent = msg; t.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { t.classList.remove("show"); }, 2600);
  }
  function setBox(name, on) {
    var el = byName(name);
    if (el && el.checked !== on) el.checked = on;
    state[name] = on;
  }
  $all("[data-name]").forEach(function (el) {
    var n = el.getAttribute("data-name");
    if (el.type === "checkbox") {
      el.checked = !!state[n];
      el.addEventListener("click", function (ev) { ev.stopPropagation(); });
      el.addEventListener("change", function () {
        state[n] = el.checked;
        // a mission and its line on the final checklist are the same achievement
        var m = /^(mission|final)\.(.+)$/.exec(n);
        if (m) setBox((m[1] === "mission" ? "final." : "mission.") + m[2], el.checked);
        if (/^quest\./.test(n)) {
          var all = $all('[data-name^="quest."]').every(function (q) { return q.checked; });
          setBox("final.quest", all);
          if (all && el.checked) toast("Quest complete: First Light unlocked, +250 XP");
        }
        if (el.checked && /^(mission|final)\./.test(n)) toast("Mission complete. Nice work!");
        save(); meter();
      });
    } else {
      el.value = state[n] || "";
      el.addEventListener("input", function () { state[n] = el.value; save(); });
    }
  });

  // final-checklist rows are links in the PDF; here the text jumps and the box ticks
  $all("a.cl[data-href]").forEach(function (a) {
    a.addEventListener("click", function (ev) {
      if (ev.target.tagName === "INPUT") return;
      ev.preventDefault();
      location.hash = a.getAttribute("data-href");
    });
  });

  // ---- progress meter
  function meter() {
    var finals = $all('input[data-name^="final."]');
    var done = finals.filter(function (f) { return f.checked; });
    var xp = done.reduce(function (s, f) { return s + (parseInt(f.getAttribute("data-xp"), 10) || 0); }, 0);
    var total = finals.reduce(function (s, f) { return s + (parseInt(f.getAttribute("data-xp"), 10) || 0); }, 0);
    document.getElementById("m-count").textContent = done.length + " / " + finals.length;
    document.getElementById("m-xp").textContent = xp + " / " + total;
    document.getElementById("m-bar").style.width = (finals.length ? (100 * done.length / finals.length) : 0) + "%";
    var xpField = byName("certificate.xp");
    if (xpField && !xpField.value && xp) xpField.placeholder = xp + " XP";
    // tick chapters in the sidebar whose mission is done
    $all(".sn-toc a").forEach(function (a) {
      var anchor = a.getAttribute("data-anchor");
      var target = document.getElementById(anchor);
      var page = target && target.closest(".page");
      var next = page && page.nextElementSibling;
      var box = (page && page.querySelector('input[data-name^="mission."]')) || (next && next.querySelector('input[data-name^="mission."]'));
      a.classList.toggle("done", a.classList.contains("nav-l1") && !!(box && box.checked && /^ch-/.test(anchor)));
    });
  }

  document.getElementById("reset").addEventListener("click", function () {
    if (!confirm("Clear every tick and answer saved in this browser?")) return;
    state = {}; save();
    $all("[data-name]").forEach(function (el) { if (el.type === "checkbox") el.checked = false; else el.value = ""; });
    meter(); toast("Progress cleared.");
  });

  // ---- filters for the glossary and the field guide
  $all("input.filter").forEach(function (f) {
    var page = f.closest(".page");
    var sel = f.getAttribute("data-filter");
    // the glossary and the field guide each run over more than one page
    var pages = [page];
    var p = page.nextElementSibling;
    while (p && p.querySelector(sel) && !p.querySelector("input.filter")) { pages.push(p); p = p.nextElementSibling; }
    f.addEventListener("input", function () {
      var q = f.value.trim().toLowerCase();
      pages.forEach(function (pg) {
        $all(sel, pg).forEach(function (it) { it.classList.toggle("hide", !!q && it.textContent.toLowerCase().indexOf(q) < 0); });
      });
    });
  });

  // ---- certificate printing
  var cert = document.getElementById("certificate");
  var certPage = cert && cert.closest(".page");
  if (certPage) {
    certPage.classList.add("cert-page");
    var b = document.createElement("button");
    b.type = "button"; b.className = "printcert"; b.textContent = "Print my certificate";
    b.addEventListener("click", function () {
      var name = byName("certificate.name");
      if (name && !name.value.trim()) { name.focus(); toast("Write your name on the certificate first."); return; }
      document.body.classList.add("print-cert");
      window.print();
      setTimeout(function () { document.body.classList.remove("print-cert"); }, 500);
    });
    certPage.appendChild(b);
  }

  // ---- sidebar: highlight where you are, close on mobile after a jump
  var links = $all(".sn-toc a");
  var targets = links.map(function (a) { return document.getElementById(a.getAttribute("data-anchor")); });
  function spy() {
    var y = window.innerHeight * 0.3, current = -1;
    targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top < y) current = i; });
    links.forEach(function (a, i) { a.classList.toggle("on", i === current); });
  }
  window.addEventListener("scroll", spy, { passive: true });
  document.querySelector(".nav-toggle").addEventListener("click", function () { document.body.classList.toggle("nav-open"); });
  links.forEach(function (a) { a.addEventListener("click", function () { document.body.classList.remove("nav-open"); }); });

  fit(); meter(); spy();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();
