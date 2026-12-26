// AEY · comportamiento del sitio: filtros, precios, formulario y aparición suave.
// SKYNET: base de AEY skynet; con esta clave pública solo se puede dejar una solicitud, no leerlas.
const SKYNET = 'https://ythxdxjnvzlbcuruvitm.supabase.co/rest/v1/rpc/send_request';
const CLAVE = 'sb_publishable_g-snlJE9OGzeGSNvusBxkw_Qkb3fQHV';
// AVISO: Apps Script (apps-script/). Avisa por correo y guarda copia en la hoja.
const AVISO = 'https://script.google.com/macros/s/AKfycbxR0JzeDgT5mHG7qcDeeCs_yUZGFRI0j-596kkWpEeRRnzccS_difB-rknLGs-hVwyoQA/exec';
const CORREO = 'infoaey@proton.me';
const EN = document.documentElement.lang === 'en'; // /en/: mismos avisos en inglés

// Filtro de soluciones
document.querySelectorAll('[data-filtro]').forEach(chip => chip.addEventListener('click', () => {
  const f = chip.dataset.filtro;
  document.querySelectorAll('[data-filtro]').forEach(c => c.setAttribute('aria-pressed', c === chip));
  document.querySelectorAll('.card[data-tipo]').forEach(card => { card.hidden = f !== 'todas' && card.dataset.tipo !== f; });
}));

// Suscripción o licencia perpetua
document.querySelectorAll('[data-plan]').forEach(btn => btn.addEventListener('click', () => {
  const plan = btn.dataset.plan;
  document.querySelectorAll('[data-plan]').forEach(b => b.setAttribute('aria-pressed', b === btn));
  document.querySelectorAll('.price [data-mes]').forEach(el => { el.textContent = el.dataset[plan === 'mes' ? 'mes' : 'licencia']; });
}));

// Formulario de contacto: llega a AEY skynet; si falla, queda la copia del aviso, y si no, el correo.
const form = document.querySelector('form.lead');
if (form) {
  // Los botones del sitio traen el mensaje en la dirección: ?mensaje=…#contacto
  const mensaje = new URLSearchParams(location.search).get('mensaje');
  if (mensaje) {
    form.mensaje.value = mensaje.slice(0, 1000);
    form.solucion.value = [...form.solucion.options].map(o => o.value).find(v => mensaje.includes(v)) || 'Aún no sé';
  }
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(form));
    const ok = form.querySelector('.ok');
    if (d.sitio) return; // trampa para robots
    if (!d.nombre.trim() || !d.contacto.trim()) {
      form.classList.add('sent'); ok.textContent = EN ? 'Please enter your name and an email or phone so we can reply.' : 'Escriba su nombre y un correo o teléfono para poder responderle.';
      (d.nombre.trim() ? form.contacto : form.nombre).focus(); return;
    }
    const boton = form.querySelector('button[type=submit]');
    boton.disabled = true;
    const envios = await Promise.allSettled([
      fetch(SKYNET, { method: 'POST', headers: { apikey: CLAVE, 'Content-Type': 'application/json' },
        body: JSON.stringify({ p_name: d.nombre, p_company: d.empresa, p_contact: d.contacto, p_interest: d.solucion, p_message: d.mensaje, p_page: location.pathname }) })
        .then(r => { if (!r.ok) throw new Error(r.status); }),
      // no-cors: Apps Script no devuelve encabezados CORS; la respuesta no se lee, pero la fila se guarda.
      fetch(AVISO, { method: 'POST', mode: 'no-cors', body: new URLSearchParams({ ...d, pagina: location.pathname }) }),
    ]);
    form.classList.add('sent');
    if (envios.some(x => x.status === 'fulfilled')) {
      ok.textContent = EN ? 'Thank you! We received your details and will reply soon.' : '¡Gracias! Ya recibimos sus datos y le responderemos pronto.';
      form.reset();
    } else {
      const a = document.createElement('a');
      a.href = `mailto:${CORREO}?subject=${encodeURIComponent('Solicitud de ' + d.nombre)}&body=${encodeURIComponent(`${d.mensaje}\n\n${d.nombre}${d.empresa ? ' · ' + d.empresa : ''}\nMe interesa: ${d.solucion}\nMi contacto: ${d.contacto}`)}`;
      a.textContent = CORREO;
      ok.textContent = EN ? 'It couldn’t be sent. Write to us at ' : 'No se pudo enviar. Escríbanos a '; ok.append(a);
    }
    boton.disabled = false;
  });
}

// Aparición suave al bajar
const io = 'IntersectionObserver' in window && new IntersectionObserver(es => es.forEach(x => {
  if (x.isIntersecting) { x.target.classList.add('on'); io.unobserve(x.target); }
}), { rootMargin: '0px 0px -8% 0px' });
document.querySelectorAll('.rise').forEach(el => io ? io.observe(el) : el.classList.add('on'));

// Frase que se revela palabra por palabra
document.querySelectorAll('.revela').forEach(el => io ? io.observe(el) : el.classList.add('on'));

// Portada: cabecera transparente sobre la apertura, sólida al bajar
const apertura = document.querySelector('.apertura');
if (apertura) {
  const nav = document.querySelector('.nav');
  const marcar = () => nav.classList.toggle('solida', scrollY > apertura.offsetHeight - 90);
  addEventListener('scroll', marcar, { passive: true }); marcar();
}

// Apertura: luz de color en movimiento (CSS); este botón la pausa y la reanuda
const pausa = document.querySelector('.apertura .pausa');
if (pausa) pausa.addEventListener('click', () => {
  const quieta = apertura.classList.toggle('quieta');
  pausa.setAttribute('aria-pressed', quieta);
  pausa.setAttribute('aria-label', EN ? (quieta ? 'Resume the animation' : 'Pause the animation') : (quieta ? 'Reanudar la animación' : 'Pausar la animación'));
});
