// Only loaded by `build.py --preview`: click the photo space to try a picture. It stays in this browser.
const slot = document.querySelector('[data-photo]'), KEY = 'hs-preview-photo';
const pick = Object.assign(document.createElement('input'), { type: 'file', accept: 'image/*' });
const show = src => { const i = new Image(); i.alt = 'Harshali Saigal'; i.src = src; slot.replaceChildren(i); };
slot.onclick = () => pick.click();
pick.onchange = async () => {
  const b = await createImageBitmap(pick.files[0]), k = Math.min(1, 1400 / Math.max(b.width, b.height));
  const c = Object.assign(document.createElement('canvas'), { width: b.width * k, height: b.height * k });
  c.getContext('2d').drawImage(b, 0, 0, c.width, c.height);
  const d = c.toDataURL('image/jpeg', 0.86);
  show(d);
  try { localStorage.setItem(KEY, d); } catch {}
};
if (localStorage.getItem(KEY)) show(localStorage.getItem(KEY));
