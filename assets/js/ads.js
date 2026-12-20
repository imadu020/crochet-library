/* Crochet Library — ad loader.
   20 Dec 2026 (ChatGPT Batch5 + Imad ads order): exactly ONE Native slot
   per page, in-flow near the tool/steps/result, labelled "Advertisement"
   when filled. No popunder, no social bar, no Smartlink, no banners.
   KEY OWED: no Adsterra keys exist for this site yet, so the slot below
   is EMPTY and removes itself — nothing shows, no blank box. When the
   site's own Native unit is registered in Adsterra, paste its invoke
   code as the "native" value (never borrow another site's key). */
window.ADS_CONFIG = {
  slots: {
    "native": "<script async data-cfasync=\"false\" src=\"https://bauval.org/21/7d5eb71d525a5ae78c67a0a60b39b778\"></script><div id=\"container-7d5eb71d525a5ae78c67a0a60b39b778\"></div>"
  }
};

/* Loader: the label appears only when the ad actually fills; a slot
   whose ad never fills removes itself after 20s; an empty config (key
   still owed) removes the slot at once. */
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function run() {
    var queue = Array.prototype.slice.call(
      document.querySelectorAll(".ad-slot[data-slot]"));
    function filled(el) {
      var ok = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        if (f.offsetHeight > 0) ok = true;
      });
      if (!ok) {
        el.querySelectorAll("[id^='container-']").forEach(function (c) {
          if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
        });
      }
      return ok;
    }
    function watch(el, label) {
      var tries = 0;
      var t = setInterval(function () {
        tries++;
        if (filled(el)) {
          el.classList.add("filled");
          label.style.display = "";
          clearInterval(t);
        } else if (tries >= 40) { /* 20s */
          clearInterval(t);
          el.remove();
        }
      }, 500);
    }
    function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[el.getAttribute("data-slot")];
      if (!code) { el.remove(); loadNext(); return; }
      if (getComputedStyle(el).display === "none") { loadNext(); return; }
      var label = document.createElement("div");
      label.className = "ad-label";
      label.textContent = "Advertisement";
      label.style.display = "none";
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(label);
      el.appendChild(body);
      watch(el, label);
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { loadNext(); return; }
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        if (old.textContent) s.textContent = old.textContent;
        var advanced = false;
        function advance() { if (!advanced) { advanced = true; runScript(); } }
        if (s.src) {
          s.onload = advance;
          s.onerror = advance;
          setTimeout(advance, 4000); /* never stall the queue */
        }
        old.replaceWith(s);
        if (!s.src) advance();
      })();
    }
    loadNext();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
