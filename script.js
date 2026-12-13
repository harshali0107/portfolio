// year in footer
document.querySelectorAll('#year').forEach(el => { el.textContent = new Date().getFullYear(); });
// reading progress on inner pages
const sheet = document.querySelector('.page');
if (sheet) {
  const update = () => {
    const r = sheet.getBoundingClientRect();
    const total = r.height - window.innerHeight;
    const p = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 1;
    sheet.style.setProperty('--p', p.toFixed(3));
  };
  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', update);
  update();
}
