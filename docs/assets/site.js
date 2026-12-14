(function () {
  "use strict";
  var input = document.getElementById("ds-filter");
  if (!input) return;

  var rows = Array.prototype.slice.call(
    document.querySelectorAll("#ds-table tbody tr")
  );
  var count = document.getElementById("ds-count");
  var template = count ? count.getAttribute("data-template") || "" : "";

  function apply() {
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
  }

  input.addEventListener("input", apply);
  apply();
})();
