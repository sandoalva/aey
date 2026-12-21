// AEY · comportamiento del sitio: filtros, precios, formulario y aparición suave.
// ENDPOINT: URL /exec de la implementación de Apps Script (apps-script/). Vacío = el formulario abre WhatsApp con los datos.
const ENDPOINT = 'https://script.google.com/macros/s/AKfycbxR0JzeDgT5mHG7qcDeeCs_yUZGFRI0j-596kkWpEeRRnzccS_difB-rknLGs-hVwyoQA/exec';
const WA = 'https://wa.me/593995370855';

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

// Formulario de contacto: guarda en la hoja de AEY (Apps Script); si no hay ENDPOINT o falla, sigue por WhatsApp.
const form = document.querySelector('form.lead');
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form));
  const ok = form.querySelector('.ok');
  if (d.sitio) return; // trampa para robots
  if (!d.nombre.trim() || !d.contacto.trim()) {
    form.classList.add('sent'); ok.textContent = 'Escriba su nombre y un WhatsApp o correo para poder responderle.';
    (d.nombre.trim() ? form.contacto : form.nombre).focus(); return;
  }
  const texto = `Hola AEY, soy ${d.nombre}${d.empresa ? ' de ' + d.empresa : ''}. Me interesa ${d.solucion}. ${d.mensaje || ''} Mi contacto: ${d.contacto}`.trim();
  const boton = form.querySelector('button[type=submit]');
  boton.disabled = true;
  let guardado = false;
  if (ENDPOINT) {
    try {
      // no-cors: Apps Script no devuelve encabezados CORS; la respuesta no se lee, pero la fila se guarda.
      await fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', body: new URLSearchParams({ ...d, pagina: location.pathname }) });
      guardado = true;
    } catch (_) { /* sigue por WhatsApp */ }
  }
  form.classList.add('sent');
  if (guardado) {
    ok.textContent = '¡Gracias! Le escribimos hoy mismo. Si prefiere, escríbanos ya por WhatsApp.';
    form.reset();
  } else {
    // Enlace normal: window.open lo bloquean algunos navegadores y marcos.
    const a = document.createElement('a');
    a.href = WA + '?text=' + encodeURIComponent(texto); a.target = '_blank'; a.rel = 'noopener';
    a.textContent = 'Abrir WhatsApp con su mensaje';
    ok.textContent = 'Su mensaje está listo: '; ok.append(a);
  }
  boton.disabled = false;
});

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
  pausa.setAttribute('aria-label', quieta ? 'Reanudar la animación' : 'Pausar la animación');
});
