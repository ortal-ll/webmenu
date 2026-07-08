(function () {
  'use strict';

  function initLoader(options) {
    var loadingScreen = document.getElementById('loadingScreen');
    var nextScreen = document.getElementById(options.nextScreenId);
    var delay = options.delay || 2400;

    function reveal() {
      if (!loadingScreen || loadingScreen.classList.contains('hidden')) return;

      loadingScreen.classList.add('hidden');

      if (nextScreen) {
        setTimeout(function () {
          nextScreen.classList.add('visible');
        }, 120);
      }
    }

    setTimeout(reveal, delay);

    window.addEventListener('load', function () {
      setTimeout(function () {
        if (loadingScreen && !loadingScreen.classList.contains('hidden')) {
          reveal();
        }
      }, delay + 200);
    });
  }

  window.FerganaLoader = { init: initLoader };
})();
