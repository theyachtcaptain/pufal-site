// Email address is assembled here so it never appears as plain text in the page source.
(function () {
  var btn = document.getElementById("email-btn");
  var out = document.getElementById("email-out");
  if (!btn || !out) return;
  btn.addEventListener("click", function () {
    var addr = btn.getAttribute("data-u") + "@" + btn.getAttribute("data-d");
    var a = document.createElement("a");
    a.href = "mailto:" + addr;
    a.textContent = addr;
    out.textContent = "";
    out.appendChild(a);
    window.location.href = "mailto:" + addr;
  });
})();
