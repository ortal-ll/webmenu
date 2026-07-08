(function () {
  'use strict';

  // Allow pinch-zoom while preventing accidental double-tap zoom on buttons
  document.addEventListener('touchstart', function () {}, { passive: true });

  // Smooth momentum scrolling on iOS
  var scrollables = document.querySelectorAll('.menu-container, .lang-screen');
  scrollables.forEach(function (el) {
    el.style.webkitOverflowScrolling = 'touch';
  });

  // Subtle press feedback for language buttons
  document.querySelectorAll('.lang-btn').forEach(function (btn) {
    btn.addEventListener('touchstart', function () {
      btn.style.transition = 'transform 0.15s ease';
    }, { passive: true });

    btn.addEventListener('touchend', function () {
      btn.style.transition = '';
    }, { passive: true });
  });
})();
