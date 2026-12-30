/* Velora theme — interactions. Works with or without GSAP loaded. */
(function () {
  'use strict';

  var gsap = window.gsap;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var animate = !!gsap && !reduce;
  if (gsap && window.ScrollTrigger) gsap.registerPlugin(window.ScrollTrigger);

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var store = {
    get: function (k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  /* ---- Toast ---------------------------------------------------------- */
  var toastEl, toastTimer;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      toastEl.setAttribute('role', 'status');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove('is-on'); }, 2600);
  }

  /* ---- Header --------------------------------------------------------- */
  function initHeader() {
    var header = $('.header');
    if (header) {
      var onScroll = function () { header.classList.toggle('is-stuck', window.scrollY > 40); };
      window.addEventListener('scroll', onScroll, { passive: true });
      onScroll();
    }
    $$('[data-announce-close]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var bar = btn.closest('.announce');
        if (bar) bar.style.display = 'none';
        store.set('velora-announce', 1);
      });
    });
    if (store.get('velora-announce')) $$('.announce').forEach(function (b) { b.style.display = 'none'; });

    var drawer = $('#MenuDrawer');
    if (drawer) {
      var setDrawer = function (open) {
        drawer.classList.toggle('is-open', open);
        document.body.classList.toggle('is-locked', open);
      };
      $$('[data-drawer-open]').forEach(function (b) { b.addEventListener('click', function () { setDrawer(true); }); });
      $$('[data-drawer-close]', drawer).forEach(function (b) { b.addEventListener('click', function () { setDrawer(false); }); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setDrawer(false); });
    }
  }

  /* ---- Hero slider ---------------------------------------------------- */
  function initHero(root) {
    var slides = $$('.slide', root);
    var dots = $$('.hero__dot', root);
    if (!slides.length) return;
    var index = 0, timer;
    var delay = (parseFloat(root.getAttribute('data-autoplay')) || 6) * 1000;

    function intro(slide) {
      if (!animate) return;
      var tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
      tl.fromTo(slide, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.5 })
        .from($$('.slide__figure--left', slide), { xPercent: -18, autoAlpha: 0, duration: 1 }, 0.05)
        .from($$('.slide__figure--right', slide), { xPercent: 18, autoAlpha: 0, duration: 1 }, 0.05)
        .from($$('.slide__blob', slide), { scale: 0.6, autoAlpha: 0, duration: 1.1, stagger: 0.08, ease: 'back.out(1.4)' }, 0)
        .from($$('.slide__big', slide), { scale: 0.7, autoAlpha: 0, duration: 0.9, ease: 'back.out(1.7)' }, 0.2)
        .from($$('.slide__off, .slide__title, .slide__text, .slide .tile-link', slide), { y: 26, autoAlpha: 0, duration: 0.7, stagger: 0.09 }, 0.45);
    }

    function go(next) {
      next = (next + slides.length) % slides.length;
      if (next === index && slides[index].classList.contains('is-active')) return;
      var prev = slides[index];
      index = next;
      var cur = slides[index];
      prev.classList.remove('is-active');
      cur.classList.add('is-active');
      if (animate) gsap.set(prev, { clearProps: 'opacity,visibility' });
      dots.forEach(function (d, i) {
        d.classList.toggle('is-active', i === index);
        d.setAttribute('aria-current', i === index ? 'true' : 'false');
      });
      intro(cur);
    }

    function play() {
      clearInterval(timer);
      if (slides.length > 1 && !reduce) timer = setInterval(function () { go(index + 1); }, delay);
    }

    dots.forEach(function (d, i) { d.addEventListener('click', function () { go(i); play(); }); });
    root.addEventListener('mouseenter', function () { clearInterval(timer); });
    root.addEventListener('mouseleave', play);

    var startX = null;
    root.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
    root.addEventListener('touchend', function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) { go(index + (dx < 0 ? 1 : -1)); play(); }
      startX = null;
    });

    slides[0].classList.add('is-active');
    if (dots[0]) dots[0].classList.add('is-active');
    intro(slides[0]);
    play();
  }

  /* ---- Carousels ------------------------------------------------------ */
  function initCarousel(section) {
    var track = $('.carousel', section);
    if (!track) return;
    var step = function (dir) {
      var item = track.firstElementChild;
      if (!item) return;
      var gap = parseFloat(getComputedStyle(track).columnGap) || 20;
      var dist = item.getBoundingClientRect().width + gap;
      var max = track.scrollWidth - track.clientWidth;
      var target = track.scrollLeft + dir * dist;
      if (dir > 0 && track.scrollLeft >= max - 4) target = 0;
      if (dir < 0 && track.scrollLeft <= 4) target = max;
      track.scrollTo({ left: target, behavior: reduce ? 'auto' : 'smooth' });
    };
    $$('[data-carousel-prev]', section).forEach(function (b) { b.addEventListener('click', function () { step(-1); }); });
    $$('[data-carousel-next]', section).forEach(function (b) { b.addEventListener('click', function () { step(1); }); });
  }

  /* ---- Scroll reveals ------------------------------------------------- */
  function initReveals() {
    if (!animate || !window.ScrollTrigger) return;
    $$('[data-reveal-group]').forEach(function (group) {
      var items = $$('[data-reveal]', group);
      if (!items.length) return;
      gsap.from(items, {
        y: 40, autoAlpha: 0, duration: 0.8, ease: 'power3.out', stagger: 0.09,
        scrollTrigger: { trigger: group, start: 'top 86%', once: true }
      });
    });
    $$('.promo__num, .deal__flag').forEach(function (el) {
      gsap.from(el, {
        scale: 0.6, autoAlpha: 0, duration: 0.8, ease: 'back.out(1.8)',
        scrollTrigger: { trigger: el, start: 'top 90%', once: true }
      });
    });
  }

  /* ---- Countdown (fixed end date) ------------------------------------- */
  function nextWeekEnd() {
    var d = new Date();
    d.setDate(d.getDate() + ((7 - d.getDay()) % 7 || 7));
    d.setHours(23, 59, 59, 0);
    return d.getTime();
  }
  function initCountdown(el) {
    var end = Date.parse(el.getAttribute('data-end') || '');
    if (!end || end < Date.now()) end = nextWeekEnd();
    var cells = {
      d: $('[data-unit="d"]', el), h: $('[data-unit="h"]', el),
      m: $('[data-unit="m"]', el), s: $('[data-unit="s"]', el)
    };
    var tick = function () {
      var left = Math.max(0, Math.floor((end - Date.now()) / 1000));
      if (cells.d) cells.d.textContent = pad(Math.floor(left / 86400));
      if (cells.h) cells.h.textContent = pad(Math.floor((left % 86400) / 3600));
      if (cells.m) cells.m.textContent = pad(Math.floor((left % 3600) / 60));
      if (cells.s) cells.s.textContent = pad(left % 60);
    };
    tick();
    setInterval(tick, 1000);
  }

  /* ---- Offer popup ---------------------------------------------------- */
  function initOffer(pop) {
    var KEY = 'velora-offer';
    var card = $('.offer__card', pop);
    var veil = $('.offer__veil', pop);
    var tab = $('#OfferTab');
    var minutes = parseFloat(pop.getAttribute('data-minutes')) || 15;
    var delay = (parseFloat(pop.getAttribute('data-delay')) || 4) * 1000;
    var code = pop.getAttribute('data-code') || '';
    var total = minutes * 60 * 1000;
    var state = store.get(KEY) || {};
    if (!state.end) { state.end = Date.now() + total; store.set(KEY, state); }
    var lastFocus = null;

    var mm = $('[data-offer-m]', pop), ss = $('[data-offer-s]', pop);
    var meter = $('.offer__meter i', pop);
    var tabTime = tab ? $('.offer-tab__time', tab) : null;

    function left() { return Math.max(0, state.end - Date.now()); }

    function tick() {
      var ms = left(), s = Math.floor(ms / 1000);
      var text = pad(Math.floor(s / 60)) + ':' + pad(s % 60);
      if (mm) mm.textContent = pad(Math.floor(s / 60));
      if (ss) ss.textContent = pad(s % 60);
      if (meter) meter.style.transform = 'scaleX(' + (ms / total).toFixed(4) + ')';
      if (tabTime) tabTime.textContent = text;
      if (ms <= 0) {
        clearInterval(ticker);
        if (tab) tab.classList.remove('is-visible');
        if (pop.classList.contains('is-open')) close(true);
      }
    }
    var ticker = setInterval(tick, 1000);
    tick();

    function open() {
      if (pop.classList.contains('is-open') || left() <= 0) return;
      lastFocus = document.activeElement;
      pop.classList.add('is-open');
      pop.classList.toggle('is-revealed', !!state.revealed);
      document.body.classList.add('is-locked');
      if (tab) tab.classList.remove('is-visible');
      if (animate) {
        gsap.killTweensOf([veil, card]);
        gsap.to(veil, { opacity: 1, duration: 0.35 });
        gsap.fromTo(card, { opacity: 0, y: 60, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.65, ease: 'back.out(1.5)' });
        gsap.from($$('.offer__body > *:not(.offer__close)', pop), { y: 18, opacity: 0, duration: 0.5, stagger: 0.05, delay: 0.2, ease: 'power2.out', clearProps: 'all' });
        gsap.fromTo($('.offer__burst', pop), { scale: 0, rotate: -40 }, { scale: 1, rotate: -8, duration: 0.8, delay: 0.35, ease: 'elastic.out(1, 0.55)' });
      } else {
        veil.style.opacity = 1; card.style.opacity = 1;
      }
      var first = $('input:not([type=hidden]), button', card);
      if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, 60);
    }

    function close(silent) {
      if (!pop.classList.contains('is-open')) return;
      state.dismissed = true; store.set(KEY, state);
      var done = function () {
        pop.classList.remove('is-open');
        document.body.classList.remove('is-locked');
        if (tab && left() > 0) tab.classList.add('is-visible');
        if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
      };
      if (animate && !silent) {
        gsap.to(card, { opacity: 0, y: 30, scale: 0.96, duration: 0.3, ease: 'power2.in' });
        gsap.to(veil, { opacity: 0, duration: 0.3, onComplete: done });
      } else {
        veil.style.opacity = 0; card.style.opacity = 0; done();
      }
    }

    function confetti() {
      if (!animate) return;
      var colors = ['#e2384d', '#f5cdd3', '#bfdfe6', '#f6d7c8', '#111111', '#f2b01e'];
      for (var i = 0; i < 44; i++) {
        var bit = document.createElement('i');
        bit.className = 'confetti';
        bit.style.background = colors[i % colors.length];
        card.appendChild(bit);
        var angle = Math.random() * Math.PI * 2, dist = 120 + Math.random() * 260;
        gsap.to(bit, {
          x: Math.cos(angle) * dist, y: Math.sin(angle) * dist + 140, rotation: Math.random() * 720 - 360,
          opacity: 0, duration: 1.3 + Math.random() * 0.7, ease: 'power2.out',
          onComplete: (function (el) { return function () { el.remove(); }; })(bit)
        });
      }
    }

    function reveal() {
      state.revealed = true; store.set(KEY, state);
      pop.classList.add('is-revealed');
      // On a live store, attach the discount to the visitor's checkout straight away
      var root = window.Shopify && window.Shopify.routes && window.Shopify.routes.root;
      if (root && code && !(window.Shopify && window.Shopify.designMode)) {
        fetch(root + 'discount/' + encodeURIComponent(code), { credentials: 'same-origin' }).catch(function () {});
      }
      confetti();
      if (animate) gsap.fromTo($('.offer__code', pop), { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease: 'back.out(2)' });
    }

    var form = $('.offer__form', pop);
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var action = form.getAttribute('action');
        if (action && action !== '#') {
          fetch(action, { method: 'POST', body: new FormData(form), headers: { Accept: 'text/html' } }).catch(function () {});
        }
        reveal();
      });
    }

    $$('[data-offer-copy]', pop).forEach(function (btn) {
      btn.addEventListener('click', function () {
        var label = btn.getAttribute('data-copied') || 'Copied';
        var done = function () { btn.textContent = label; toast(code + ' copied — paste it at checkout'); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code).then(done, done);
        else done();
      });
    });

    $$('[data-offer-close]', pop).forEach(function (b) { b.addEventListener('click', function () { close(); }); });
    document.addEventListener('keydown', function (e) {
      if (!pop.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') {
        var f = $$('a[href], button, input:not([type=hidden])', card).filter(function (el) { return el.offsetParent !== null; });
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });
    if (tab) tab.addEventListener('click', open);

    var designMode = window.Shopify && window.Shopify.designMode;
    if (designMode) {
      document.addEventListener('shopify:section:select', function (e) { if (e.target.contains(pop)) open(); });
      document.addEventListener('shopify:section:deselect', function (e) { if (e.target.contains(pop)) close(true); });
      return;
    }

    if (left() <= 0) return;
    if (state.dismissed) {
      if (tab) tab.classList.add('is-visible');
    } else {
      setTimeout(open, delay);
    }
    // One exit-intent reminder for visitors who closed it without taking the code
    document.addEventListener('mouseout', function (e) {
      if (e.relatedTarget || e.clientY > 0 || state.revealed || state.exitShown) return;
      state.exitShown = true; store.set(KEY, state);
      open();
    });
  }

  /* ---- Add to cart ---------------------------------------------------- */
  function setCount(n) {
    $$('[data-cart-count]').forEach(function (el) {
      el.textContent = n;
      if (animate) gsap.fromTo(el, { scale: 1.8 }, { scale: 1, duration: 0.5, ease: 'back.out(3)' });
    });
  }
  function initCart() {
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-add]');
      if (!btn) return;
      e.preventDefault();
      var id = btn.getAttribute('data-add');
      var name = btn.getAttribute('data-name') || 'Item';
      var root = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || null;
      if (root && id) {
        btn.disabled = true;
        fetch(root + 'cart/add.js', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({ items: [{ id: Number(id), quantity: 1 }] })
        })
          .then(function (r) { if (!r.ok) throw new Error('add failed'); return fetch(root + 'cart.js'); })
          .then(function (r) { return r.json(); })
          .then(function (cart) { setCount(cart.item_count); toast(name + ' added to your bag'); })
          .catch(function () { toast('Sorry, that could not be added'); })
          .then(function () { btn.disabled = false; });
      } else {
        var cur = parseInt(($('[data-cart-count]') || {}).textContent, 10) || 0;
        setCount(cur + 1);
        toast(name + ' added to your bag');
      }
    });
  }

  /* ---- Product gallery ------------------------------------------------ */
  function initGallery() {
    $$('.product__thumbs button').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var main = $('.product__main img');
        if (!main) return;
        main.src = btn.getAttribute('data-full');
        main.removeAttribute('srcset');
        $$('.product__thumbs button').forEach(function (b) { b.classList.toggle('is-active', b === btn); });
      });
    });
  }

  function boot() {
    initHeader();
    $$('.hero').forEach(initHero);
    $$('[data-carousel-section]').forEach(initCarousel);
    $$('[data-countdown]').forEach(initCountdown);
    $$('.offer').forEach(initOffer);
    initCart();
    initGallery();
    initReveals();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
