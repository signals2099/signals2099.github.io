/* Tín Hiệu Từ 2099: hiệu ứng giải mã tiêu đề, thanh tiến độ đọc, sao chép liên kết, nhớ ngôn ngữ. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Nhớ ngôn ngữ người đọc đã chọn (để trang gốc lần sau vào đúng bản)
  function store(lang) { try { localStorage.setItem("lang", lang); } catch (e) {} }
  store(document.documentElement.lang);
  document.querySelectorAll("[data-setlang]").forEach(function (a) {
    a.addEventListener("click", function () { store(a.getAttribute("data-setlang")); });
  });

  // Tiêu đề "giải mã" từ ký tự nhiễu thành chữ thật
  var el = document.querySelector("[data-decode]");
  if (el && !reduce) {
    var text = el.textContent, glyphs = "01<>/\\|#%&*+=ΣΞΛ▓▒░";
    el.setAttribute("aria-label", text);
    var span = document.createElement("span");
    span.setAttribute("aria-hidden", "true");
    el.textContent = "";
    el.appendChild(span);
    var start = null, dur = 1300;
    var step = function (t) {
      if (!start) start = t;
      var k = Math.min(1, (t - start) / dur), n = Math.floor(k * text.length), out = "";
      for (var i = 0; i < text.length; i++) {
        var c = text[i];
        out += (i < n || c === " ") ? c : glyphs[(Math.random() * glyphs.length) | 0];
      }
      span.textContent = out;
      if (k < 1) requestAnimationFrame(step); else span.textContent = text;
    };
    requestAnimationFrame(step);
  }

  // Thanh tiến độ đọc
  var bar = document.querySelector(".progress i"), post = document.querySelector("article.post");
  if (bar && post) {
    var tick = false;
    var upd = function () {
      var r = post.getBoundingClientRect(), h = r.height - window.innerHeight;
      var k = h > 0 ? Math.min(1, Math.max(0, -r.top / h)) : 1;
      bar.style.transform = "scaleX(" + k + ")";
      tick = false;
    };
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  // Sao chép liên kết bài
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var url = b.getAttribute("data-copy"), label = b.textContent;
      var done = function () { b.textContent = b.getAttribute("data-done"); setTimeout(function () { b.textContent = label; }, 1800); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, function () { window.prompt("", url); });
      } else { window.prompt("", url); }
    });
  });
})();
