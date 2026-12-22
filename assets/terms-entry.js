/* First-visit website terms acknowledgment. No network requests or tracking. */
(() => {
  'use strict';
  const VERSION = '2026-12-22.1';
  const KEY = 'wholewren:website-terms';
  const legalPaths = new Set(['/terms.html', '/privacy.html', '/cookies.html', '/acceptable-use.html', '/accessibility.html', '/ai-policy.html']);
  if (legalPaths.has(window.location.pathname)) return;
  let accepted = false;
  for (const storage of ['localStorage', 'sessionStorage']) {
    try { accepted ||= window[storage].getItem(KEY) === VERSION; } catch (_) {}
  }
  if (accepted) return;
  if (!document.body || document.getElementById('ww-terms-entry')) return;
  const dialog = document.createElement('dialog');
  dialog.id = 'ww-terms-entry';
  dialog.setAttribute('aria-labelledby', 'ww-entry-title');
  dialog.setAttribute('aria-describedby', 'ww-entry-description');
  dialog.innerHTML = `<div class="ww-entry-kicker">WHOLEWREN</div>
    <h2 id="ww-entry-title">Welcome to Wholewren</h2>
    <p id="ww-entry-description">Please review and accept our website <a href="/terms.html">Terms of service</a> before continuing. Our <a href="/privacy.html">Privacy policy</a> explains how we handle personal information.</p>
    <p class="ww-entry-small">This remembers your choice in this browser only. It does not authorize marketing, tracking or any separate use of your data.</p>
    <div class="ww-entry-actions"><button type="button" class="ww-entry-primary">Accept terms &amp; continue</button><button type="button" class="ww-entry-secondary">Decline</button></div>
    <p class="ww-entry-status" role="status" hidden></p>`;
  const style = document.createElement('style');
  style.textContent = `#ww-terms-entry{box-sizing:border-box;color:#27231f;background:#fffdf9;border:1px solid #e5ded5;border-radius:24px;padding:clamp(22px,6vw,38px);width:min(92vw,510px);max-height:85dvh;overflow:auto;box-shadow:0 24px 80px #26211e3d;font:400 16px/1.6 Inter,system-ui,sans-serif}
  #ww-terms-entry::backdrop{background:#211d19b3;backdrop-filter:blur(8px)}
  #ww-terms-entry h2{font:600 clamp(25px,5vw,32px)/1.17 Poppins,Inter,system-ui,sans-serif;margin:8px 0 16px;letter-spacing:-.04em;color:inherit}
  #ww-terms-entry p{margin:0 0 14px;color:inherit}#ww-terms-entry a{color:#82472e;text-decoration:underline;text-underline-offset:3px}#ww-terms-entry .ww-entry-kicker{letter-spacing:.16em;font-size:12px;font-weight:700;color:#82472e}
  #ww-terms-entry .ww-entry-small{font-size:13px;color:#615b54}#ww-terms-entry .ww-entry-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
  #ww-terms-entry button{font:600 15px/1.4 Inter,system-ui,sans-serif;border-radius:999px;padding:13px 19px;min-height:48px;cursor:pointer;border:1px solid #9b5539}
  #ww-terms-entry .ww-entry-primary{background:#82472e;color:white;flex:1}#ww-terms-entry .ww-entry-secondary{background:transparent;color:#82472e}
  #ww-terms-entry :focus-visible{outline:3px solid #9b5539;outline-offset:3px}
  #ww-terms-entry .ww-entry-status{margin-top:14px;font-size:14px}
  @media(max-width:400px){#ww-terms-entry .ww-entry-actions{flex-direction:column}#ww-terms-entry button{width:100%}}`;
  document.head.append(style);
  document.body.append(dialog);
  const primary = dialog.querySelector('.ww-entry-primary');
  const secondary = dialog.querySelector('.ww-entry-secondary');
  const status = dialog.querySelector('.ww-entry-status');
  // Legal links remain accessible without accepting. The user's incoming page can be reopened with Back.
  dialog.addEventListener('cancel', event => event.preventDefault());
  secondary.addEventListener('click', () => {
    status.hidden = false;
    status.textContent = 'You have not accepted the terms. You can read our terms or privacy policy, or leave this website.';
    primary.focus();
  });
  primary.addEventListener('click', () => {
    for (const storage of ['localStorage', 'sessionStorage']) {
      try { window[storage].setItem(KEY, VERSION); } catch (_) {}
    }
    dialog.close();
    dialog.remove();
  });
  dialog.showModal();
  primary.focus();
})();
