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
