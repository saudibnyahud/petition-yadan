function copyLink() {
  const url = window.location.href.split('?')[0].split('/confirmation')[0];
  navigator.clipboard.writeText(url).then(() => {
    const btn = document.querySelector('.share-btn.copy');
    if (btn) {
      const orig = btn.textContent;
      btn.textContent = '✓ Copié !';
      btn.style.background = '#16a34a';
      setTimeout(() => { btn.textContent = orig; btn.style.background = ''; }, 2000);
    }
  }).catch(() => {
    prompt('Copiez ce lien :', window.location.origin);
  });
}

// Animate counter on load
document.addEventListener('DOMContentLoaded', () => {
  const el = document.querySelector('.counter-current');
  if (!el) return;
  const target = parseInt(el.textContent.replace(/\s/g, ''), 10);
  if (isNaN(target) || target === 0) return;
  const duration = 1200;
  const start = Math.max(0, target - Math.ceil(target * 0.08));
  const startTime = performance.now();
  function update(now) {
    const elapsed = now - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const ease = 1 - Math.pow(1 - progress, 3);
    const current = Math.round(start + (target - start) * ease);
    el.textContent = current.toLocaleString('fr-FR');
    if (progress < 1) requestAnimationFrame(update);
    else el.textContent = target.toLocaleString('fr-FR');
  }
  requestAnimationFrame(update);
});
