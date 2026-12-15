// Devuelve el HTML de cada pegatina. Uso: st('round', {x, y, s, r})
const H = '../../assets/hand/';
const heartPath = 'M50 88 C20 66 2 50 2 28 C2 12 14 2 28 2 C38 2 46 8 50 16 C54 8 62 2 72 2 C86 2 98 12 98 28 C98 50 80 66 50 88 Z';
const S = {
  round: `<div class="round"><img class="w" src="${H}perdon-negro.svg"><div class="tx a">Día 01</div><div class="tx b">Sin rencor ®</div><div class="gl"></div></div>`,
  heart: `<div class="heart"><svg viewBox="0 0 100 90"><defs><radialGradient id="hg" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#ff5a6e"/><stop offset=".35" stop-color="#d3142f"/><stop offset=".8" stop-color="#9c0a20"/><stop offset="1" stop-color="#6e0614"/></radialGradient><radialGradient id="hh" cx=".3" cy=".22" r=".22"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><path d="${heartPath}" fill="#fff" stroke="#fff" stroke-width="7" stroke-linejoin="round"/><path d="${heartPath}" fill="url(#hg)"/><ellipse cx="30" cy="22" rx="17" ry="10" fill="url(#hh)" transform="rotate(-25 30 22)"/></svg><img class="w" src="${H}perdon-negro.svg"></div>`,
  losiento: `<div class="cut" style="width:3.4em"><img src="${H}lo-siento-negro.svg"></div>`,
  hora: `<div class="cut" style="width:2.6em;position:relative"><img src="${H}hora-0347-cereza.svg" style="width:72%;margin:0 0 0 14%;padding-top:.22em"><img src="${H}circulo-cereza.svg" style="position:absolute;left:0;top:0;width:100%"></div>`,
  urgente: `<div class="urg"><img class="w" src="${H}urgente-cereza.svg"><div class="gl"></div></div>`,
  label: `<div class="lab"><div class="mono">PERDÓN® · RAMO N.º 0347</div><div class="big">12 rosas<br>rojas</div><div class="mono">GRAVEDAD: ALTA</div><div class="bars"></div><div class="gl"></div></div>`,
  otravez: `<div class="pill"><img class="w" src="${H}otra-vez-negro.svg"><div class="gl"></div></div>`,
  oval: `<div class="oval"><div class="tx">Abierto<br>24 h<br>Madrid</div><div class="gl"></div></div>`,
  ya: `<div class="cut" style="width:1.2em"><img src="${H}ya-cereza.svg"></div>`,
  deverdad: `<div class="cut" style="width:3em"><img src="${H}de-verdad-cereza.svg"></div>`,
};
function st(k, o) { return `<div class="st" style="left:${o.x}px;top:${o.y}px;font-size:${o.s}px;transform:rotate(${o.r || 0}deg)">${S[k]}</div>`; }
