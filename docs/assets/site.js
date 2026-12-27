(function () {
  "use strict";

  // Dataset index: live filter over the table rows.
  var input = document.getElementById("ds-filter");
  if (input) {
    var rows = Array.prototype.slice.call(
      document.querySelectorAll("#ds-table tbody tr")
    );
    var count = document.getElementById("ds-count");
    var template = count ? count.getAttribute("data-template") || "" : "";

    var apply = function () {
      var q = input.value.trim().toLowerCase();
      var shown = 0;
      rows.forEach(function (row) {
        var hit = !q || (row.getAttribute("data-search") || "").indexOf(q) !== -1;
        row.hidden = !hit;
        if (hit) shown += 1;
      });
      if (count) {
        count.textContent = template
          .replace("{n}", String(shown))
          .replace("{total}", String(rows.length));
      }
    };

    input.addEventListener("input", apply);
    apply();
  }

  // Paper library: the page ships the A-share list; the full list loads from papers.json.
  var tools = document.querySelector(".paper-tools");
  if (tools && window.fetch) {
    fetch(tools.getAttribute("data-src")).then(function (r) { return r.json(); }).then(function (d) {
      var $ = function (id) { return document.getElementById(id); };
      var list = $("pl"), more = $("pm"), hits = [], shown = 0;
      var el = function (tag, text) { var n = document.createElement(tag); n.textContent = text; return n; };
      var draw = function () {
        hits.slice(shown, shown + 50).forEach(function (p) {
          var li = document.createElement("li"), a = el("a", p[1]);
          a.href = "https://arxiv.org/abs/" + p[0];
          a.target = "_blank";
          a.rel = "noopener";
          a.title = p[2];
          li.appendChild(a);
          li.appendChild(el("span", p[3]));
          li.appendChild(el("small", d.topics[p[5]] + " · " + p[4] + (p[6] & 8 ? " · 附 PDF" : "")));
          list.appendChild(li);
        });
        shown = Math.min(shown + 50, hits.length);
        more.hidden = shown >= hits.length;
      };
      var run = function () {
        var words = $("pq").value.trim().toLowerCase().split(/\s+/), topic = $("pt").value;
        var need = ($("pa").checked ? 1 : 0) + ($("pd").checked ? 2 : 0) + ($("pp").checked ? 8 : 0);
        hits = d.papers.filter(function (p) {
          if ((p[6] & need) !== need || (topic !== "" && p[5] !== +topic)) return false;
          var t = (p[1] + " " + p[2] + " " + p[3] + " " + p[0]).toLowerCase();
          return words.every(function (w) { return t.indexOf(w) !== -1; });
        });
        list.textContent = "";
        shown = 0;
        $("pc").textContent = "共 " + hits.length + " 篇" + (hits.length ? "" : "，换个词或去掉几个勾选试试");
        draw();
      };
      ["pq", "pt", "pa", "pd", "pp"].forEach(function (id) { $(id).addEventListener("input", run); });
      more.addEventListener("click", draw);
      tools.hidden = false;
      run();
    }).catch(function () {});
  }

  // Copy buttons on every code block.
  var zh = (document.documentElement.lang || "").indexOf("zh") === 0;
  var labels = zh ? ["复制", "已复制"] : ["Copy", "Copied"];
  Array.prototype.forEach.call(document.querySelectorAll("pre"), function (pre) {
    var code = pre.querySelector("code");
    if (!code || !navigator.clipboard) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = labels[0];
    btn.addEventListener("click", function () {
      navigator.clipboard.writeText(code.textContent).then(function () {
        btn.textContent = labels[1];
        setTimeout(function () { btn.textContent = labels[0]; }, 1500);
      });
    });
    pre.appendChild(btn);
  });
})();
