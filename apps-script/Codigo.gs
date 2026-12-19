/**
 * AEY · receptor del formulario de contacto del sitio web.
 * Cada solicitud queda en la hoja «Solicitudes» y llega un aviso por correo a quien implementa el script.
 * La hoja se crea sola la primera vez y su id se guarda en las propiedades del script.
 */
const HOJA = 'Solicitudes';
const CAMPOS = ['nombre', 'empresa', 'contacto', 'solucion', 'mensaje', 'pagina'];
const LIMITE = { nombre: 80, empresa: 100, contacto: 100, solucion: 40, mensaje: 1000, pagina: 60 };

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.sitio) return respuesta({ ok: true }); // trampa para robots: se ignora en silencio
  const d = {};
  CAMPOS.forEach(c => { d[c] = limpiar(p[c], LIMITE[c]); });
  if (!d.nombre || !d.contacto) return respuesta({ ok: false, error: 'Faltan nombre o contacto' });

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    libro().getSheetByName(HOJA).appendRow([new Date(), d.nombre, d.empresa, d.contacto, d.solucion, d.mensaje, d.pagina, 'Nueva']);
  } finally {
    lock.releaseLock();
  }
  try {
    MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'AEY · nueva solicitud: ' + d.nombre,
      `${d.nombre}${d.empresa ? ' (' + d.empresa + ')' : ''}\nContacto: ${d.contacto}\nLe interesa: ${d.solucion}\n\n${d.mensaje}\n\nHoja: ${libro().getUrl()}`);
  } catch (err) { console.warn('No se pudo enviar el aviso: ' + err); } // la fila ya quedó guardada
  return respuesta({ ok: true });
}

function doGet() {
  return respuesta({ ok: true, servicio: 'AEY · formulario de contacto' });
}

/** Texto plano, sin fórmulas (evita que «=…» se ejecute en la hoja) y con tope de largo. */
function limpiar(v, max) {
  let s = String(v || '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);
  // Apóstrofo: texto literal. Evita fórmulas («=…») y que un teléfono pierda su 0 inicial.
  if (/^[=+\-@0-9]/.test(s)) s = "'" + s;
  return s;
}

function libro() {
  const props = PropertiesService.getScriptProperties();
  const id = props.getProperty('LIBRO_ID');
  if (id) return SpreadsheetApp.openById(id);
  const ss = SpreadsheetApp.create('AEY · Solicitudes del sitio web');
  const h = ss.getSheets()[0].setName(HOJA);
  h.appendRow(['Fecha', 'Nombre', 'Empresa', 'Contacto', 'Le interesa', 'Mensaje', 'Página', 'Estado']);
  h.setFrozenRows(1);
  h.getRange('1:1').setFontWeight('bold').setBackground('#0e2552').setFontColor('#ffffff');
  props.setProperty('LIBRO_ID', ss.getId());
  return ss;
}

function respuesta(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

/** Prueba manual desde el editor: crea la hoja y deja una fila de ejemplo. */
function probar() {
  doPost({ parameter: { nombre: 'Prueba', contacto: '0990000000', solucion: 'AEY Go', mensaje: '=SUMA(1;1) no debe ejecutarse', pagina: '/prueba' } });
  console.log(libro().getUrl());
}
