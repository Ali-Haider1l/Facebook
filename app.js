(function () {
  "use strict";
  var status = document.getElementById("status");
  var tiles = Array.prototype.slice.call(document.querySelectorAll(".tile"));
  var searchInput = document.getElementById("searchInput");
  var searchBtn = document.getElementById("searchBtn");
  var focusables = function () {
    return Array.prototype.slice.call(document.querySelectorAll("button:not([disabled]),input:not([disabled])"));
  };
  function openPage(url, label) {
    status.textContent = "Opening " + label + " on Facebook…";
    window.location.href = url;
  }
  tiles.forEach(function (tile) {
    tile.addEventListener("click", function () {
      openPage(tile.getAttribute("data-url"), tile.getAttribute("data-name"));
    });
  });
  function doSearch() {
    var query = searchInput.value.replace(/^\s+|\s+$/g, "");
    if (!query) {
      status.textContent = "Type something to search on Facebook.";
      searchInput.focus();
      return;
    }
    openPage("https://www.facebook.com/search/top/?q=" + encodeURIComponent(query), "Facebook search");
  }
  searchBtn.addEventListener("click", doSearch);
  searchInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter" || event.keyCode === 13) {
      event.preventDefault();
      doSearch();
    }
  });
  document.getElementById("reloadBtn").addEventListener("click", function () {
    window.location.reload();
  });
  document.addEventListener("keydown", function (event) {
    var key = event.key;
    var code = event.keyCode;
    var elements = focusables();
    var current = elements.indexOf(document.activeElement);
    if (key === "ArrowRight" || code === 39) {
      if (document.activeElement === searchInput) return;
      event.preventDefault();
      elements[Math.min(elements.length - 1, Math.max(0, current + 1))].focus();
    } else if (key === "ArrowLeft" || code === 37) {
      if (document.activeElement === searchInput) return;
      event.preventDefault();
      elements[Math.max(0, current - 1)].focus();
    } else if (key === "ArrowDown" || code === 40) {
      if (document.activeElement === searchInput) {
        event.preventDefault();
        tiles[0].focus();
      }
    } else if (key === "ArrowUp" || code === 38) {
      if (tiles.indexOf(document.activeElement) !== -1 && tiles.indexOf(document.activeElement) < 4) {
        event.preventDefault();
        searchInput.focus();
      }
    } else if (key === "Escape" || key === "Back" || key === "BrowserBack" || code === 461 || code === 10009) {
      if (document.activeElement === searchInput) {
        searchInput.blur();
        event.preventDefault();
      }
    }
  });
  window.addEventListener("load", function () {
    var first = document.querySelector(".tile-home");
    if (first) first.focus();
  });
}());