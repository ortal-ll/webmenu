(function () {
  'use strict';

  var FAST_MENU_DELAY = 320;
  var FAST_HOME_DELAY = 400;
  var DEFAULT_MENU_DELAY = 900;
  var DEFAULT_HOME_DELAY = 2400;

  function initLoader(options) {
    var loadingScreen = document.getElementById('loadingScreen');
    var nextScreen = document.getElementById(options.nextScreenId);
    var mode = options.mode || 'home';
    var delay = options.delay;
    var revealGap = 120;

    if (delay == null) {
      if (mode === 'menu' && sessionStorage.getItem('fergana_fast_menu') === '1') {
        sessionStorage.removeItem('fergana_fast_menu');
        delay = FAST_MENU_DELAY;
        revealGap = 60;
      } else if (mode === 'home' && sessionStorage.getItem('fergana_fast_home') === '1') {
        sessionStorage.removeItem('fergana_fast_home');
        delay = FAST_HOME_DELAY;
        revealGap = 80;
      } else {
        delay = mode === 'menu' ? DEFAULT_MENU_DELAY : DEFAULT_HOME_DELAY;
      }
    }

    function reveal() {
      if (!loadingScreen || loadingScreen.classList.contains('hidden')) return;

      loadingScreen.classList.add('hidden');

      if (nextScreen) {
        setTimeout(function () {
          nextScreen.classList.add('visible');
        }, revealGap);
      }
    }

    if (delay <= 0) {
      reveal();
      return;
    }

    setTimeout(reveal, delay);

    window.addEventListener('load', function () {
      setTimeout(function () {
        if (loadingScreen && !loadingScreen.classList.contains('hidden')) {
          reveal();
        }
      }, delay + 150);
    });
  }

  function markFastMenu() {
    try {
      sessionStorage.setItem('fergana_fast_menu', '1');
    } catch (e) {}
  }

  function markFastHome() {
    try {
      sessionStorage.setItem('fergana_fast_home', '1');
    } catch (e) {}
  }

  window.FerganaLoader = { init: initLoader };
  window.FerganaNav = { markFastMenu: markFastMenu, markFastHome: markFastHome };
})();
