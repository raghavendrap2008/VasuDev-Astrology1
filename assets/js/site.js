// Never shown inside another site's frame (clickjacking).
if (window.top !== window.self) window.top.location = window.location.href;
// The email address is put together here, so spam robots reading the page source do not find it.
const addr = ['astrokrishna999', 'gmail.com'].join('@');
document.querySelectorAll('[data-mail]').forEach(a => {
  const subject = a.dataset.subject ? '?subject=' + encodeURIComponent(a.dataset.subject) : '';
  a.href = 'mailto:' + addr + subject;
  if (a.hasAttribute('data-mail-show')) a.textContent = addr;
});
document.querySelectorAll('form[data-mailto-form]').forEach(f => {
  f.action = 'https://formsubmit.co/' + addr;
  f.dataset.endpoint = 'https://formsubmit.co/ajax/' + addr;
});

// craft motions (magnetic buttons, glides, menus, place search...): loaded after this file has set up the forms
import('./craft.js?v=2');
