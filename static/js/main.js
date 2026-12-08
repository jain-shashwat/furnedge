(function () {
  'use strict';

  // Header shadow + back-to-top
  const header = document.querySelector('.header');
  const toTop = document.querySelector('.to-top');
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 10);
    toTop && toTop.classList.toggle('show', y > 600);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile nav
  const burger = document.querySelector('.burger');
  const nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      document.body.style.overflow = open ? 'hidden' : '';
    });
    nav.querySelectorAll('.nav-item > a').forEach((a) => {
      a.addEventListener('click', (e) => {
        if (window.matchMedia('(max-width: 960px)').matches) {
          e.preventDefault();
          a.parentElement.classList.toggle('open');
        }
      });
    });
  }

  // Hero slider
  const slides = document.querySelectorAll('.hero-slide');
  const dots = document.querySelectorAll('.hero-dots button');
  if (slides.length > 1) {
    let i = 0, timer;
    const go = (n) => {
      slides[i].classList.remove('active'); dots[i] && dots[i].classList.remove('active');
      i = (n + slides.length) % slides.length;
      slides[i].classList.add('active'); dots[i] && dots[i].classList.add('active');
    };
    const start = () => { clearInterval(timer); timer = setInterval(() => go(i + 1), 6000); };
    dots.forEach((d, n) => d.addEventListener('click', () => { go(n); start(); }));
    start();
  }

  // Horizontal sliders (testimonials etc.)
  document.querySelectorAll('[data-slider]').forEach((wrap) => {
    const track = wrap.querySelector('.slider-track');
    const id = wrap.dataset.slider;
    document.querySelectorAll(`[data-slider-prev="${id}"], [data-slider-next="${id}"]`).forEach((btn) => {
      btn.addEventListener('click', () => {
        const dir = btn.hasAttribute('data-slider-next') ? 1 : -1;
        const card = track.firstElementChild;
        const step = card ? card.getBoundingClientRect().width + 26 : 300;
        const atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 5;
        if (dir === 1 && atEnd) track.scrollTo({ left: 0, behavior: 'smooth' });
        else track.scrollBy({ left: dir * step, behavior: 'smooth' });
      });
    });
  });

  // Reveal on scroll
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 }) : null;
  document.querySelectorAll('.reveal').forEach((el) => io ? io.observe(el) : el.classList.add('in'));

  // Count-up stats
  const counters = document.querySelectorAll('[data-count]');
  const countIO = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target, end = parseInt(el.dataset.count, 10), dur = 1600, t0 = performance.now();
      const tick = (t) => {
        const p = Math.min((t - t0) / dur, 1);
        el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))).toLocaleString('en-IN');
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
      countIO.unobserve(el);
    });
  }, { threshold: 0.5 }) : null;
  counters.forEach((c) => countIO ? countIO.observe(c) : null);

  // Product gallery thumbnails
  const mainImg = document.querySelector('[data-main-img]');
  document.querySelectorAll('[data-thumb]').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (!mainImg) return;
      mainImg.src = btn.dataset.thumb;
      document.querySelectorAll('[data-thumb]').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
    });
  });

  // Lightbox
  const lb = document.querySelector('.lightbox');
  if (lb) {
    const img = lb.querySelector('img');
    let group = [], idx = 0;
    const show = (n) => { idx = (n + group.length) % group.length; img.src = group[idx]; };
    document.addEventListener('click', (e) => {
      const a = e.target.closest('[data-lightbox]');
      if (!a) return;
      e.preventDefault();
      const name = a.dataset.lightbox;
      const items = [...document.querySelectorAll(`[data-lightbox="${name}"]`)];
      group = items.map((x) => x.getAttribute('href') || x.dataset.src);
      show(items.indexOf(a));
      lb.classList.add('open');
    });
    const close = () => lb.classList.remove('open');
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
    lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
    document.addEventListener('keydown', (e) => {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  // Auto-dismiss flash messages
  document.querySelectorAll('.messages .alert').forEach((m) => setTimeout(() => m.remove(), 6000));
})();
