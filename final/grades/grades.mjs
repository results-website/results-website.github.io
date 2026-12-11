import {payload} from './payload.mjs';

const status = document.querySelector('#status');
const decode = value => Uint8Array.from(atob(value.replaceAll('-','+').replaceAll('_','/')), char => char.charCodeAt(0));
const keyText = new URLSearchParams(location.hash.slice(1)).get('key');
const score = (lower,upper) => lower === null ? 'Pending' : lower === upper ? String(lower) : lower+'–'+upper;
if (keyText) {
  try {
    if (!/^[A-Za-z0-9_-]{43}$/.test(keyText)) throw new Error('Invalid key');
    history.replaceState(null,'',location.pathname);
    const key = await crypto.subtle.importKey('raw',decode(keyText),{name:'AES-GCM'},false,['decrypt']);
    const plain = await crypto.subtle.decrypt({name:'AES-GCM',iv:decode(payload.iv)},key,decode(payload.ciphertext));
    const rows = JSON.parse(new TextDecoder().decode(plain));
    const ready = rows.filter(row=>row.ready).length;
    status.textContent = `${rows.length} sheets · ${ready} scores ready · ${rows.length-ready} held for review`;
    const filter = document.querySelector('#pending');
    const body = document.querySelector('#rows');
    const render = () => {
      body.replaceChildren();
      for (const row of rows) {
        if (filter.checked && row.ready) continue;
        const tr = body.insertRow();
        const suggested = row.suggestions.map(s=>`${s.version}: ${score(s.lower,s.upper)}`).join(', ');
        for (const value of [row.page,row.version||'Pending',score(row.lower,row.upper),row.ready?'Ready':'Review',suggested||'—']) {
          tr.insertCell().textContent = value;
        }
      }
    };
    filter.addEventListener('change',render);
    render();
    document.querySelector('#sheet-grades').hidden = false;
  } catch (error) {
    status.textContent = 'Could not open the grades. Reopen the complete private link.';
  }
}
