(function () {
  "use strict";
  var status = document.getElementById("status");
  var buttons = Array.prototype.slice.call(document.querySelectorAll("button"));
  function launch(url) {
    status.textContent = "Opening Facebook…";
    // Use top-level navigation: embedded Facebook login can be blocked by frame security.
    window.location.href = url;
  }
  document.getElementById("openFacebook").addEventListener("click", function () {
    launch("https://www.facebook.com/");
  });
  document.getElementById("openMobile").addEventListener("click", function () {
    launch("https://m.facebook.com/");
  });
  document.addEventListener("keydown", function (event) {
    var current = buttons.indexOf(document.activeElement);
    if (event.key === "ArrowRight" || event.keyCode === 39) {
      event.preventDefault(); buttons[Math.min(buttons.length - 1, current + 1)].focus();
    } else if (event.key === "ArrowLeft" || event.keyCode === 37) {
      event.preventDefault(); buttons[Math.max(0, current - 1)].focus();
    } else if (event.key === "Enter" || event.keyCode === 13) {
      if (document.activeElement && document.activeElement.tagName === "BUTTON") document.activeElement.click();
    } else if (event.key === "Back" || event.keyCode === 461 || event.keyCode ===  BrowserBack) {
      // Let webOS handle its native Back behavior.
    }
  });
}());