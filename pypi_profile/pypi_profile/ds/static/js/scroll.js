(function () {
  var key = 'scroll:' + location.pathname;
  var saved = sessionStorage.getItem(key);
  if (saved !== null) { document.documentElement.scrollTop = +saved; }
  window.addEventListener('pagehide', function () {
    sessionStorage.setItem(key, document.documentElement.scrollTop);
  });
})();
