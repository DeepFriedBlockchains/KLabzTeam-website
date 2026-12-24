const menu = document.querySelector('#menu');
menu.addEventListener('click', () => {
  menu.setAttribute('aria-expanded', menu.getAttribute('aria-expanded') !== 'true');
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) menu.setAttribute('aria-expanded', 'false');
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    menu.setAttribute('aria-expanded', 'false');
    menu.focus();
  }
});

const steps = document.querySelectorAll('.steps button');
steps.forEach(step => step.addEventListener('click', () => {
  steps.forEach(item => item.setAttribute('aria-pressed', item === step));
  document.querySelector('#roadmap p').textContent = step.dataset.info;
}));

const reduced = matchMedia('(prefers-reduced-motion: reduce)');
let pauseTimer;
function ripple(x, y) {
  if (reduced.matches || document.querySelector('dialog[open]')) return;
  for (let delay of [0, 200, 400]) {
    const ring = document.createElement('span');
    ring.className = 'ring';
    ring.style.cssText = 'left:' + x + 'px;top:' + y + 'px;animation-delay:' + delay + 'ms';
    ring.onanimationend = () => ring.remove();
    document.body.append(ring);
  }
}
document.addEventListener('pointermove', event => {
  clearTimeout(pauseTimer);
  if (event.pointerType === 'mouse') {
    pauseTimer = setTimeout(() => ripple(event.clientX, event.clientY), 160);
  }
});
document.documentElement.addEventListener('pointerleave', () => clearTimeout(pauseTimer));
document.addEventListener('pointerdown', event => {
  clearTimeout(pauseTimer);
  ripple(event.clientX, event.clientY);
});

// Cache narrow bands of the lake once and move them on the compositor.
const scene = document.querySelector('.scene');
const lake = scene.querySelector('.lake');
for (let row = 0; row < 6; row++) {
  const band = document.createElement('i');
  band.style.backgroundPosition = 'center ' + (row + 6) * 100 / 11 + '%';
  band.style.animationDelay = (-row * .67) + 's';
  lake.appendChild(band);
}
new IntersectionObserver(([entry]) => {
  scene.classList.toggle('paused', !entry.isIntersecting);
}).observe(scene);
reduced.addEventListener('change', () => {
  document.querySelectorAll('.ring').forEach(ring => ring.remove());
});
