document.getElementById('year').textContent = new Date().getFullYear();

// "Copy email address" button: handy for people who write from webmail.
const copyButton = document.querySelector('.copy-email');
if (copyButton) {
  if (navigator.clipboard) {
    const label = copyButton.textContent;
    copyButton.addEventListener('click', () => {
      navigator.clipboard.writeText(copyButton.dataset.email).then(() => {
        copyButton.textContent = copyButton.dataset.done;
        setTimeout(() => { copyButton.textContent = label; }, 2500);
      });
    });
  } else {
    copyButton.hidden = true;
  }
}

// Locations: local time in each office, refreshed every 30 seconds.
(() => {
  const cells = document.querySelectorAll('.loc-time[data-tz]');
  if (!cells.length || !window.Intl) return;
  const lang = document.documentElement.lang || 'en';
  const render = () => cells.forEach((el) => {
    try {
      const time = new Intl.DateTimeFormat(lang, { hour: '2-digit', minute: '2-digit', hourCycle: 'h23', timeZone: el.dataset.tz }).format(new Date());
      el.textContent = el.dataset.label;
      const b = document.createElement('b');
      b.textContent = time;
      el.appendChild(b);
    } catch (e) { /* unknown time zone: leave empty */ }
  });
  render();
  setInterval(render, 30000);
})();

// Mobile menu: below 1100px the section links sit behind a Menu button.
(() => {
  const header = document.querySelector('.site-header');
  const button = header && header.querySelector('.menu-toggle');
  const panel = document.getElementById('site-menu');
  if (!button || !panel) return;
  button.hidden = false;
  const setOpen = (open) => {
    header.classList.toggle('menu-open', open);
    button.setAttribute('aria-expanded', String(open));
  };
  button.addEventListener('click', () => setOpen(button.getAttribute('aria-expanded') !== 'true'));
  panel.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && header.classList.contains('menu-open')) { setOpen(false); button.focus(); }
  });
  document.addEventListener('click', (e) => { if (!header.contains(e.target)) setOpen(false); });
  window.matchMedia('(min-width: 1101px)').addEventListener('change', (e) => { if (e.matches) setOpen(false); });
})();

// Pause/Play for the client cards carousel (moving content needs a pause control, WCAG 2.2.2).
(() => {
  const button = document.querySelector('.xp-toggle');
  const marquee = document.getElementById('xp-marquee');
  if (!button || !marquee) return;
  button.hidden = false;
  const label = button.querySelector('.xp-toggle-label');
  button.addEventListener('click', () => {
    const paused = button.getAttribute('aria-pressed') !== 'true';
    button.setAttribute('aria-pressed', String(paused));
    marquee.classList.toggle('is-paused', paused);
    label.textContent = paused ? button.dataset.play : button.dataset.pause;
  });
})();
