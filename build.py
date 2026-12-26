#!/usr/bin/env python3
"""Arma las páginas del sitio de AEY con una sola cabecera y un solo pie.
Uso: python3 build.py   → escribe los .html en esta carpeta. Editar los textos aquí, no en los .html."""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote

AQUI = Path(__file__).parent
# cambia con cada cambio de estilos o JS, para que el navegador no use la copia vieja
import hashlib
VERSION = hashlib.sha1((AQUI / "css/web.css").read_bytes() + (AQUI / "js/aey.js").read_bytes()).hexdigest()[:8]
CORREO = "infoaey@proton.me"


def contacto(texto=""):
    """Formulario de la portada, con el mensaje ya escrito (js/aey.js lo lee de la dirección)."""
    return "index.html" + (f"?mensaje={quote(texto)}" if texto else "") + "#contacto"


ICON = {
    "correo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/></svg>',
    "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8Z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>',
    "steps": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 20h4v-5h4v-5h4V5h4"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9Z"/></svg>',
}

LINEAS = {
    "stock": dict(nombre="abas", clase="stock", foto="bodega", badge="Más vendido",
                  lema="Cada unidad, en su lugar.", lema_html="Cada unidad, <em>en su lugar.</em>",
                  corto="Inventario, ingresos, despachos, kárdex, compras y caducidades por sede.",
                  sub="Inventario por sede para laboratorios, clínicas, distribuidoras y bodegas. Sepa qué tiene, qué falta y qué vence, sin hojas sueltas.",
                  cta="Quiero ordenar mi inventario", cta_msg="Hola AEY, quiero ordenar mi inventario con abas.",
                  feats=[("Stock por bodega, percha y piso", "Cada producto con sus lotes y su estado: disponible, por agotarse o agotado."),
                         ("Semáforo de caducidad", "Al despachar sale primero lo que vence antes."),
                         ("Kárdex de cada producto", "Entrada, salida, saldo y quién lo hizo. En Excel y PDF."),
                         ("Despachos con comprobante", "A cada área o punto de venta, en tránsito hasta que lo reciben."),
                         ("Reponer", "Mínimos calculados con el consumo real y prioridad A, B y C."),
                         ("Informes", "Valor de bodega, rotación, sin movimiento y por vencer, siempre con su periodo.")],
                  precio="Próximamente",
                  precio_det="Estamos terminando abas. Escríbanos y le avisamos apenas esté listo.",
                  capturas=("stock-escritorio", "Pantalla de abas en la computadora: valor en bodega, productos bajo mínimo y movimientos del día", "stock-inicio", "abas en el celular: valor en bodega y productos por atender"),
                  precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale abas.",
                  faq=[("¿Sirve si tengo varias sedes?", "Sí. El plan base ordena una sede; el plan pro maneja varias, cada una con sus bodegas y el total de la empresa."),
                       ("¿Puedo cargar lo que ya tengo en Excel?", "Sí. En la implementación cargamos sus productos y existencias. Si los datos están muy desordenados, la migración se cotiza aparte."),
                       ("¿Qué pasa con mis datos?", "Viven en la cuenta de Google de su empresa. Son suyos, aunque deje de usar el sistema.")]),
    "corporate": dict(nombre="incor", clase="corp", foto="oficina", badge="Para gerencia",
                      lema="La empresa, en orden.", lema_html="La empresa, <em>en orden.</em>",
                      corto="ERP corporativo: facturación electrónica, nómina con décimos y horas extra, contabilidad y estados financieros, impuestos, cierres y documentos por cargo.",
                      sub="El ERP corporativo de su empresa: factura, calcula la nómina, lleva la contabilidad y arma los estados financieros. Lo que hoy se hace a mano, lo hace incor.",
                      cta="Quiero incor", cta_msg="Hola AEY, quiero el ERP incor.",
                      feats=[("Facturación electrónica", "Autorizada por el SRI al instante y enviada al cliente por WhatsApp."),
                             ("Nómina sin calculadora", "Sueldos, horas extra, décimos, IESS y liquidaciones, calculados."),
                             ("Contabilidad al día", "Cada movimiento genera su asiento; balances y estados financieros, listos."),
                             ("Portada por cargo", "Cada persona entra y ve lo que le toca hacer hoy."),
                             ("Documentos y manuales", "La versión vigente, en un solo lugar."),
                             ("Mensajes de Gerencia", "Con confirmación de lectura: sabe quién se enteró.")],
                      precio="Próximamente",
                      precio_det="Estamos terminando incor. Escríbanos y le avisamos apenas esté listo.",
                      capturas=("corp-escritorio", "Portada de incor en la computadora: ventas del mes, mensaje de Gerencia, pendientes y cierres por revisar", "corp-portada", "incor en el celular: ventas del mes y mensaje de Gerencia"),
                      precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale incor.",
                      faq=[("¿Cuándo sale?", "Próximamente. Escríbanos y le avisamos apenas esté listo."),
                           ("¿Se conecta con abas?", "Sí. Las compras y facturas de bodega pasan a Administración para su seguimiento y pago."),
                           ("¿Reemplaza a mi sistema contable?", "Sí. incor emite sus facturas electrónicas, lleva la contabilidad, la nómina y las declaraciones, y arma los estados financieros. Su contador entra con su propio acceso para revisarlos y firmarlos.")]),
    "go": dict(nombre="pixi", clase="lite", foto="tienda", badge="Para la EPS",
                 lema="Lo simple, bien hecho.", lema_html="Lo simple, <em>bien hecho.</em>",
                 corto="El ERP de la economía popular: ventas, fiado, metas y stock desde el celular para tiendas, comedores, huecas y emprendimientos.",
                 sub="El ERP de la economía popular. Ventas, fiado, metas y stock desde el celular para tiendas, comedores, huecas y todo emprendimiento: herramientas de gestión empresarial, al alcance de todos.",
                 cta="Avíseme cuando salga", cta_msg="Hola AEY, quiero saber cuándo sale pixi.",
                 feats=[("Vender en segundos", "Registre cada venta desde el celular."),
                        ("Stock al día", "Mercadería o ingredientes: se descuenta solo."),
                        ("Por reponer", "Le avisa qué se está acabando."),
                        ("Caja del día", "Cuánto vendió hoy, sin sumar a mano."),
                        ("Compras", "Anote lo que compra y a quién."),
                        ("Hecho para el celular", "Sin computadora ni instalaciones.")],
                 precio="$19 al mes", precio_det="Llega en el segundo trimestre de 2027. Al lanzamiento: dos meses de prueba, sin costo de implementación.",
                 capturas=("go-escritorio", "pixi en la computadora: productos a la izquierda y la venta por cobrar a la derecha", "go-vender", "pixi en el celular: nueva venta con productos y botón Cobrar"),
                 precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale pixi.",
                 faq=[("¿Sirve para mi comedor o mi hueca?", "Sí. Usted le dice cuánto rinde su olla y con qué ingredientes la hace; pixi calcula el costo de cada porción y descuenta los ingredientes cuando cocina."),
                      ("¿Necesito computadora?", "No. pixi funciona en el celular; si tiene computadora, también la puede usar."),
                      ("¿Hay contrato de permanencia?", "No. Se paga mes a mes y puede dejarlo cuando quiera."),
                      ("¿Y si mi negocio crece?", "Pasa a abas con sus datos, sin empezar de cero.")]),
}

# Equipos: mockups de Canva con la captura original nítida compuesta encima (img/equipos/<captura>-<tipo>.webp).
# De frente en la página de cada sistema; inclinados solo en el inicio (y el monitor de Professional).
# Tamaños de cada tipo de render (ancho, alto) para reservar espacio y evitar saltos.
TAM = {"laptop": (1600, 957), "monitor": (1600, 1233), "monitor-angulo": (1600, 1563), "tel": (700, 1431), "tel-angulo": (900, 1122)}
EQUIPO = {"pro-escritorio": "monitor-angulo", "corp-escritorio": "monitor"}  # el resto, portátil (MacBook 1512×982)


def _equipo(clase, img, tipo, alt):
    w, h = TAM[tipo]
    return f'<figure class="{clase}"><img src="img/equipos/{img}-{tipo}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'


def telefono(img, alt, clase="", tipo="tel"):
    """iPhone con la captura del sistema (de frente, o inclinado en el inicio)."""
    return _equipo(f"phone {tipo} {clase}".strip(), img, tipo, alt)


def computadora(img, alt):
    tipo = EQUIPO.get(img, "laptop")
    return _equipo(f"equipo {tipo}", img, tipo, alt)


def maqueta(esc, alt_esc, tel, alt_tel, tel_tipo="tel"):
    return f'<div class="mock rise">{computadora(esc, alt_esc)}{telefono(tel, alt_tel, tipo=tel_tipo)}</div>'


def charm(nombre, clase="charm"):
    return f'<img class="{clase}" src="charms/{nombre}.svg" alt="" width="140" height="145" loading="lazy">'


def stk(nombre, clase, alt=""):
    """Sticker o doodle de stickers/: en línea si lleva texto (usa la letra de la página), si no como imagen."""
    if nombre == "sello-guayaquil":
        svg = open(f"stickers/{nombre}.svg", encoding="utf-8").read().replace('role="img" aria-label="Hecho en Guayaquil"', 'aria-hidden="true"')
        return f'<span class="stk {clase}">{svg}</span>'
    return f'<img class="stk {clase}" src="stickers/{nombre}.svg" alt="{alt}" width="160" height="160" loading="lazy">'


# Orden de la serie Home: de menor a mayor costo y complejidad.
ORDEN = ("go", "corporate", "stock")
STK_LINEA = {"stock": "caja-stock", "corporate": "organigrama-corporate", "go": "celular-go"}


GALERIA = [
    ("stock-inicio", "abas: inicio con el valor en bodega", "abas", "Valor en bodega y lo que hay que atender"),
    ("stock-producto", "abas: producto con su nivel y su kárdex", "abas", "Cada producto con su kárdex"),
    ("stock-listo", "abas: despacho registrado con su comprobante", "abas", "Despacho registrado, con comprobante"),
    ("corp-portada", "incor: portada con ventas del mes y mensaje de Gerencia", "incor", "La portada de Gerencia"),
    ("corp-mensaje", "incor: mensaje de Gerencia con botón Enterado", "incor", "Mensajes con «Enterado»"),
    ("corp-cierre", "incor: cierre diario por forma de pago", "incor", "Cierre diario, por forma de pago"),
    ("go-main", "pixi: inicio con la venta del día", "pixi", "La caja del día en el celular"),
    ("go-vender", "pixi: nueva venta", "pixi", "Vender en segundos"),
]

# Serie Home, por suscripción, y la entrada a Professional. (cabecera, clase, sticker, desde, monto, periodo, detalle, botón, enlace)
PRECIOS = {
    "go": ("pixi", "lite", "celular-go", "Llega en Q2 2027", "$19", "al mes", "Al lanzamiento: dos meses de prueba, sin costo de implementación.", "Avíseme cuando salga", contacto("Hola AEY, quiero saber cuándo sale pixi.")),
    "stock": ("abas", "stock", "caja-stock", "Inventario por lotes", "Próximamente", "precio al lanzamiento", "Stock por bodega y percha, caducidades, kárdex, despachos y reposición.", "Avíseme cuando salga", contacto("Hola AEY, quiero saber cuándo sale abas.")),
    "corporate": ("incor", "corp", "organigrama-corporate", "ERP corporativo", "Próximamente", "precio al lanzamiento", "Accesos por cargo, documentos, mensajes de Gerencia, cierres y pendientes.", "Avíseme cuando salga", contacto("Hola AEY, quiero saber cuándo sale incor.")),
    "inbis": ("inbis", "pro", "grafica", "Licencia renovable", "Cotización", "según sus sedes", "Inventario y administración de todas sus sedes en un solo sistema, con contrato a largo plazo.", "Pedir cotización", contacto("Hola AEY, quiero una cotización de inbis.")),
    "sastre": ("AEY sastre", "pro", "grafica", "Proyecto a medida", "Cotización", "según el proyecto", "Intranet y ERP diseñados para su empresa, desde cero.", "Conversar mi proyecto", contacto("Hola AEY, quiero conversar sobre un proyecto con AEY sastre.")),
}

# Planes de Corporate (brief): nombre, mensualidad, implementación, alcance.
# Mientras Corporate esté «próximamente», la web muestra planes y funciones sin montos.
PLANES_CORP = [("mini", "$29", "$100", "5 usuarios · 1 sede"), ("pro", "$79", "$200", "15 usuarios · 3 sedes"), ("frontier", "desde $149", "desde $350", "Según su empresa")]
# Para quién es cada plan de Corporate y qué incluye (S = incluido, "" = no incluido; otro texto = alcance)
PARA_CORP = [("mini", "El negocio con su primer equipo: un local, el dueño y hasta 4 personas."),
             ("pro", "La empresa con áreas y sucursales: hasta 3 sedes y 15 personas que se coordinan."),
             ("frontier", "El grupo de empresas: muchas sedes, directorio y control de cada movimiento.")]
FUNC_CORP = [
    ("Comunicación y documentos", [
        ("Portada por cargo, con fotos de la empresa", "S", "S", "S"),
        ("Mensajes de Gerencia con «Enterado», por cargo y con archivos", "S", "S", "S"),
        ("Manuales y documentos por cargo, siempre la versión vigente", "S", "S", "S"),
        ("Directorio de la empresa", "S", "S", "S"),
        ("Memorandos y cartas numerados, con firma interna", "", "S", "S"),
        ("Organigrama y mapas de procesos", "", "S", "S"),
        ("Control de documentos: versiones, aprobación y difusión con acta", "", "", "S")]),
    ("Caja y finanzas", [
        ("Cierre diario por forma de pago", "1 caja", "Por sede", "Por sede y empresa"),
        ("Caja chica y vales", "S", "S", "S"),
        ("Facturas por pagar, con el XML del SRI", "S", "S", "S"),
        ("Cuentas por cobrar: antigüedad y gestiones", "S", "S", "S"),
        ("Calendario de obligaciones: impuestos, IESS, permisos y seguros", "S", "S", "S"),
        ("Finanzas del mes: ventas, gastos, por cobrar y por pagar", "S", "S", "S"),
        ("Comprobantes de egreso e impresión de cheques", "", "S", "S"),
        ("Crédito con proveedores: cupo y vencimientos", "", "S", "S"),
        ("Contratos con clientes y su vigencia", "", "S", "S"),
        ("Análisis financiero: punto de equilibrio, liquidez y flujo de caja", "", "S", "S"),
        ("Control del gasto por cuenta", "", "S", "S"),
        ("Activos de la empresa: custodio, mantenimiento y etiquetas", "", "S", "S")]),
    ("Facturación electrónica", [
        ("Facturas autorizadas por el SRI al instante, con su firma electrónica", "S", "S", "S"),
        ("Notas de crédito y de débito", "S", "S", "S"),
        ("Envío al cliente por correo y WhatsApp, con su PDF (RIDE)", "S", "S", "S"),
        ("Clientes y productos guardados, con su IVA", "S", "S", "S"),
        ("Cada factura pasa sola a por cobrar, a la contabilidad y al IVA", "S", "S", "S"),
        ("Puntos de emisión", "1", "Uno por sede", "Por sede y empresa"),
        ("Comprobantes de retención y liquidaciones de compra", "", "S", "S"),
        ("Guías de remisión", "", "S", "S"),
        ("Facturas recurrentes: arriendos, mensualidades y contratos", "", "S", "S")]),
    ("Nómina y personal", [
        ("Fichas, contratos y documentos del personal, con vencimientos", "S", "S", "S"),
        ("Rol de pagos calculado: sueldo, comisiones, bonos y descuentos", "Mensual", "Mensual o quincenal", "Mensual o quincenal"),
        ("Horas extra: suplementarias al 50 % y extraordinarias al 100 %", "S", "S", "S"),
        ("Décimo tercero y décimo cuarto, acumulados o mes a mes, según elija cada persona", "S", "S", "S"),
        ("Aportes al IESS, fondos de reserva y planilla lista para subir", "S", "S", "S"),
        ("Vacaciones: días ganados, tomados y su pago", "S", "S", "S"),
        ("Descuentos en el rol: atrasos, faltas, préstamos del IESS, pensiones alimenticias y anticipos", "S", "S", "S"),
        ("Liquidación al salir: proporcionales, desahucio, despido y acta de finiquito", "S", "S", "S"),
        ("Utilidades del 15 %, repartidas por días y cargas", "S", "S", "S"),
        ("Rol de cada persona en su celular, con firma de recibido", "S", "S", "S"),
        ("Retención del impuesto a la renta del personal y formulario 107", "", "S", "S"),
        ("Asistencia: atrasos, faltas y horas extra, directo al rol", "", "S", "S"),
        ("Solicitudes del personal: vacaciones y permisos", "", "S", "S"),
        ("Costo del personal por área y sede", "", "S", "S")]),
    ("Contabilidad y estados financieros", [
        ("Asientos automáticos: cada venta, compra, cierre y rol se contabiliza solo", "S", "S", "S"),
        ("Plan de cuentas de la Superintendencia de Compañías, adaptable", "S", "S", "S"),
        ("Libro diario, mayor y balance de comprobación", "S", "S", "S"),
        ("Estado de resultados del mes y del año", "S", "S", "S"),
        ("Balance general (estado de situación financiera)", "S", "S", "S"),
        ("Conciliación bancaria con el estado de cuenta", "1 cuenta", "S", "S"),
        ("Declaraciones del SRI listas para subir", "IVA", "IVA, retenciones y ATS", "IVA, retenciones y ATS"),
        ("Acceso para su contador: revisa, ajusta y firma", "S", "S", "S"),
        ("Flujo de efectivo y cambios en el patrimonio", "", "S", "S"),
        ("Depreciación de activos fijos, mes a mes", "", "S", "S"),
        ("Impuesto a la renta anual y conciliación tributaria", "", "S", "S"),
        ("Estados financieros para la Superintendencia, con notas", "", "S", "S"),
        ("Presupuesto contra lo real, por cuenta", "", "S", "S"),
        ("Cierre del mes y del año, con períodos bloqueados", "", "S", "S"),
        ("Centros de costo por área y sede", "", "S", "S"),
        ("Estados financieros consolidados del grupo", "", "", "S")]),
    ("Gestión y control", [
        ("Pendientes con semáforo y recordatorios", "S", "S", "S"),
        ("Imprimibles en PDF", "S", "Con su logo", "Con su logo"),
        ("Cargos y permisos", "3 cargos", "Los que necesite", "Con organigrama"),
        ("Sedes", "1", "Hasta 3, comparadas", "Según uso"),
        ("Aprobaciones de cierres, gastos y compras", "", "Un nivel", "Varios niveles"),
        ("Tablero de tareas por proyecto", "", "S", "S"),
        ("Metas e indicadores por sede", "", "S", "S"),
        ("Reporte semanal para la dirección, por correo", "", "S", "S"),
        ("Encuesta de clientes: de dónde llegan", "", "S", "S"),
        ("Mejora continua: quejas, hallazgos y acciones", "", "", "S"),
        ("Registro de auditoría: quién hizo qué y cuándo", "", "", "S")]),
    ("Accionistas y grupo", [
        ("Accionistas: participaciones, juntas, actas y dividendos", "", "S", "S"),
        ("Informes para accionistas y directorio", "", "", "S"),
        ("Varias empresas y consolidado del grupo", "", "", "S")]),
    ("Conexiones y servicio", [
        ("Conexión con abas, con una sola cuenta", "", "S", "S"),
        ("Importar ventas desde Excel y exportar a Google Sheets", "", "S", "S"),
        ("Conexión con otros sistemas", "", "", "S"),
        ("Usuarios", "5", "15", "Según uso"),
        ("Soporte", "Por correo, horario laboral", "Prioritario", "Responsable asignado")])]


def celda_corp(v):
    if v == "S":
        return '<td><span class="si" aria-hidden="true"></span><span class="sr">Incluido</span></td>'
    return f'<td>{v}</td>' if v else '<td><span class="no" aria-hidden="true">—</span><span class="sr">No incluido</span></td>'


# Planes de Stock (sin cifras en la web): plan, para quién, alcance
PARA_STOCK = [("base", "La bodega que quiere orden: lotes, caducidades, kárdex, despachos y reposición.", "1 sede · hasta 300 productos"),
              ("pro", "La operación que decide en equipo: suma S&OP, inspección de bodegas y proveedores ISO.", "Una o varias sedes")]
FUNC_STOCK = [(g, [(f, "S", "S") for f in fs]) for g, fs in [
    ("Inventario", ["Stock por bodega, percha y piso, con lotes", "Semáforo de caducidad: sale primero lo que vence antes", "Productos con o sin caducidad",
                    "Kárdex de cada producto, en Excel y PDF", "Cuarentena de lotes vencidos o dañados", "Catálogo con SKU automático"]),
    ("Movimientos", ["Ingresos por factura, guía o sin documento", "Recepción contra el pedido: aptas, dañadas y faltantes", "Despachos con comprobante y recepción",
                     "Pedidos de las áreas", "Traslados, egresos y bajas", "Devoluciones a bodega"]),
    ("Reposición y compras", ["Reponer: mínimos calculados con el consumo real", "Prioridad A, B y C", "Pedido de compra por proveedor, con seguimiento", "Proveedores"]),
    ("Control e informes", ["Cuadre de bodega con aprobación", "Informes: valor, rotación, sin movimiento, consumo y por vencer", "Aviso diario por correo",
                            "Cargos, permisos y registro de auditoría", "Celular y computadora", "Conexión con incor"])]] + [
    ("Solo en abas pro", [(f, "", "S") for f in ["Deliberación S&OP, con acta en PDF", "Inspección de bodegas", "Matriz ISO 9001 de proveedores", "Varias sedes"]])]
FUERA_STOCK = "Despacho fraccionado, aduana de retenidos, cadena de frío, autorizaciones de Dirección Técnica, consumo traducido a pruebas y membretes por documento"


def planes(clave):
    """Planes y tabla de funciones de un producto, sin montos mientras esté «próximamente»."""
    if clave == "corporate":
        tarjetas = [(n, para, a) for (n, para), (_, _, _, a) in zip(PARA_CORP, PLANES_CORP)]
        h2, func, pie = 'Tres planes. <span class="gris">Cada uno, para un tamaño de empresa.</span>', FUNC_CORP, ""
    else:
        tarjetas, func = PARA_STOCK, FUNC_STOCK
        h2 = 'base o pro. <span class="gris">Lo demás, a medida.</span>'
        pie = f'<p class="fino a-medida"><b>A medida, con AEY sastre:</b> {FUERA_STOCK.lower()[0] + FUERA_STOCK[1:]}.</p>'
    cols = [n for n, _, _ in tarjetas]
    cards = "".join(panel(plogo_plan(clave, n, n == "pro"), para, f'<p class="alcance">{a}</p>', "plan") for n, para, a in tarjetas)
    def grupo(i, g, fs):
        # Cada grupo plegable: su nombre y cuántas funciones trae, para leer la tabla por partes.
        iguales = sum(len(set(v)) == 1 for _, *v in fs)
        resumen = f"{len(fs)} funciones" + (" · en todos los planes" if iguales == len(fs) else f" · {len(fs) - iguales} cambian entre planes")
        filas = "".join(f'<tr class="{"igual" if len(set(v)) == 1 else "dif"}"><th scope="row">{f}</th>{"".join(celda_corp(x) for x in v)}</tr>' for f, *v in fs)
        return f'''<details class="fgrupo"{" open" if i == 0 else ""}><summary><b>{g}</b><span>{resumen}</span></summary>
        <table><caption class="sr">{g}</caption><thead class="fcols"><tr><th scope="col">Función</th>{"".join(f'<th scope="col">{c}</th>' for c in cols)}</tr></thead><tbody>{filas}</tbody></table></details>'''
    total = sum(len(fs) for _, fs in func)
    return f'''<div class="titulo planes-t">{tag('Planes')}<h2>{h2}</h2></div>
    <div class="tres planes-{len(cols)}">{cards}</div>
    <div class="tabla funciones plegable rise">
      <div class="f-cab"><p>Qué incluye cada plan de {LINEAS[clave]['nombre']} <small>{total} funciones en {len(func)} grupos</small></p>
        <label class="solo-dif"><input type="checkbox"> Ver solo lo que cambia</label></div>
      <div class="f-planes" aria-hidden="true" style="--n:{len(cols)}"><span></span>{"".join(f'<span>{c}</span>' for c in cols)}</div>
      {"".join(grupo(i, g, fs) for i, (g, fs) in enumerate(func))}
    </div>
    {pie}'''

# Las tres formas de trabajar con AEY: serie Home, inbis y AEY sastre (sin montos para inbis y sastre por ahora).
MODOS = [("Para quién", "Micro y pequeña empresa: pocas sedes, operación simple.", "Medianas empresas y cadenas con varias sedes.", "Empresas con procesos que ningún sistema cubre."),
         ("Qué recibe", "pixi, incor o abas, listos para usar.", "Un solo sistema que une inventario y administración de todas sus sedes.", "Un sistema diseñado desde cero para su operación."),
         ("Cómo se parece", "Un terno hecho: le ajustamos las mangas y el ancho.", "Un terno de línea, con muchos más ajustes.", "Ir al sastre: un terno hecho a su medida."),
         ("Quién se adapta", "Su empresa a AEY; ajustamos lo justo.", "inbis se configura para su operación; los módulos nuevos se cotizan aparte.", "El sistema a su empresa."),
         ("Cómo se paga", "Mensualidad + implementación. pixi no tiene implementación.", "Licencia renovable, con contrato a largo plazo.", "Proyecto cotizado según lo que se construye."),
         ("Sus datos", "Son suyos, en la cuenta de Google de su empresa.", "Son suyos, en la cuenta de Google de su empresa.", "Son suyos, en la cuenta de Google de su empresa.")]


# ======================= Sitio v3: Suno para la página, GenToo para la comunicación, la pieza de AEY para el tono =======================
# Dirección pública de cada línea (la clave interna sigue siendo go/corporate/stock).
URL = {"go": "pixi", "corporate": "incor", "stock": "abas"}
def url(k): return URL.get(k, k) + ".html"


NAV = [("Series", "index.html#series", "grid"), ("Home", "home.html", "home"), ("Professional", "professional.html", "pro"),
       ("Precios", "precios.html", "tag"), ("Nosotros", "nosotros.html", "user")]
ICON["pro"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/></svg>'
ICON["ig"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>'
ICON["in"] = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3V9.5Zm6.5 0h3.8v1.6h.06c.53-1 1.84-2.06 3.78-2.06 4.05 0 4.8 2.66 4.8 6.12V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4V9.5Z"/></svg>'
ICON["globo"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3Z"/></svg>'
ICON["user"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'
NOMBRE = {"stock": "abas", "corporate": "incor", "go": "pixi", "inbis": "inbis", "professional": "Professional", "sastre": "sastre", "home": "Home"}
SERIE = ("professional", "sastre", "home")  # logos de serie: «AEY» en degradado + nombre en navy; los productos van solos, en minúscula


def enlace(h, pagina):
    return h[10:] if pagina == "index" and h.startswith("index.html#") else h


def plogo(k, claro=False):
    """Logo en texto vivo (Switzer). Producto: su nombre en minúscula y en degradado. Serie: «AEY» en degradado + nombre en navy o blanco."""
    cl = f'plogo {k}{" claro" if claro else ""}'
    return f'<span class="{cl}"><b>AEY</b>{NOMBRE[k]}</span>' if k in SERIE else f'<span class="{cl}"><b>{NOMBRE[k]}</b></span>'


def plogo_plan(k, plan, claro=False):
    """Producto con su plan al lado, en navy y peso normal: «abas base», «incor frontier»."""
    return f'<span class="plogo {k} plan{" claro" if claro else ""}"><b>{NOMBRE[k]}</b><span>{plan}</span></span>'


def cabecera(pagina):
    cur = lambda h: ' aria-current="page"' if h == f"{pagina}.html" else ""
    enlaces = "".join(f'<a href="{enlace(h, pagina)}"{cur(h)}>{t}</a>' for t, h, _ in NAV)
    isla = "".join(f'<a href="{enlace(h, pagina)}"{cur(h)}>{ICON[i]}<span>{t}</span></a>' for t, h, i in NAV)
    return f'''<a class="skip" href="#main">Saltar al contenido</a>
<header class="nav">
  <div class="wrap">
    <a class="marca" href="index.html" aria-label="AEY Enterprise Solutions, inicio"><b>AEY</b><span>Enterprise Solutions</span></a>
    <nav aria-label="Principal">{enlaces}</nav>
    <a class="btn" href="{contacto('Hola AEY, quiero una cotización.')}">Cotizar</a>
  </div>
</header>
<nav class="isla" aria-label="Menú">{isla}<a class="contacto" href="{contacto()}">{ICON['correo']}<span>Contacto</span></a></nav>'''


def pie(pagina):
    return f'''<footer class="pie">
  <div class="wrap">
    <div class="pie-a">
      <div class="pie-marca">
        <div class="firma-aey"><img src="logos/aey-icono-azul.png" alt="AEY" width="448" height="446" loading="lazy"><p>the<br>business<br>engineering<br>company.</p></div>
        <p class="pie-lema"><b>AEY Enterprise Management Solutions</b>Engineering Business Success.</p>
        <a class="pie-cta" href="{contacto('Hola AEY, quiero una demostración.')}"><span class="flecha">Agendar una demostración</span></a>
        <div class="pie-tel"><a href="mailto:{CORREO}">{ICON['correo']}{CORREO}</a></div>
      </div>
      <nav class="pie-links" aria-label="Pie">
        <div><b>Serie Home</b><a href="home.html">La serie</a><a href="pixi.html">pixi</a><a href="incor.html">incor</a><a href="abas.html">abas</a></div>
        <div><b>Serie Professional</b><a href="professional.html">La serie</a><a href="professional.html#inbis">inbis</a><a href="professional.html#sastre">AEY sastre</a></div>
        <div><b>AEY</b><a href="precios.html">Precios</a><a href="nosotros.html">Nosotros</a><a href="index.html#contacto">Contacto</a></div>
      </nav>
    </div>
    <div class="pie-fin">
      <p class="legal">© 2026 Christian N. Sandoval Alvarado, con el nombre comercial AEY Enterprise Management Solutions · Guayaquil.</p>
      <div class="redes"><a class="idioma" href="#idioma">IDIOMA</a><a href="https://www.instagram.com/aeycorporate/" target="_blank" rel="noopener" aria-label="AEY en Instagram">{ICON['ig']}</a><a href="https://www.linkedin.com/company/aeyenterprisesolutions/" target="_blank" rel="noopener" aria-label="AEY en LinkedIn">{ICON['in']}</a></div>
    </div>
  </div>
</footer>'''


def documento(pagina, titulo, descripcion, cuerpo, color="#132C61"):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(titulo)}</title>
<meta name="claude:search" content="Sitio web de AEY Enterprise Solutions, que ofrece sistemas de gestión en dos series: AEY Home (pixi, incor y abas, por suscripción, para la micro y pequeña empresa) y AEY Professional (inbis, con licencia renovable, y AEY sastre, a medida, para la mediana empresa). Muestra precios, el equipo y contacto por formulario o correo.">
<meta name="description" content="{escape(descripcion)}">
<meta name="theme-color" content="{color}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(descripcion)}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://sandoalva.github.io/aey/img/compartir.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="iconos/aey-64.png">
<link rel="apple-touch-icon" href="iconos/aey-180.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="fonts/Switzer-Medium.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="css/web.css?v={VERSION}">
</head>
<body class="p-{pagina}">
{cabecera(pagina)}
<main id="main">
{cuerpo}
</main>
{pie(pagina)}
<script src="js/aey.js?v={VERSION}" defer></script>
</body>
</html>
'''


def tag(t, clase=""):
    return f'<p class="tag {clase}">{t}</p>'


def btn(texto, href, clase=""):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'<a class="btn {clase}" href="{href}"{ext}>{texto}</a>'


def panel(t, d, extra="", clase=""):
    return f'<div class="panel {clase} rise"><h3>{t}</h3>{extra}<p>{d}</p></div>'


def precio_card(k):
    head, clase, _, desde, monto, per, det, boton, href = PRECIOS[k]
    return f'''<article class="precio {clase} rise">
      {plogo(k, clase == "pro")}
      <p class="desde">{desde}</p><p class="monto">{monto}<small>{per}</small></p>
      <p class="det">{det}</p>
      {btn(boton, href, "claro" if clase == "pro" else "")}
    </article>'''


def tabla_modos():
    filas = "".join(f"<tr><th scope=\"row\">{q}</th><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for q, a, b, c in MODOS)
    return f'''<div class="tabla rise"><table>
      <caption>Serie Home, inbis o AEY sastre: en qué se diferencian</caption>
      <thead><tr><th scope="col"><span class="sr">Tema</span></th><th scope="col">{plogo('home')}<small>Suscripción</small></th><th scope="col">{plogo('inbis')}<small>Licencia renovable</small></th><th scope="col">{plogo('sastre')}<small>Proyecto a medida</small></th></tr></thead>
      <tbody>{filas}</tbody></table></div>'''


def faq(items):
    return f'<section class="sec faq" aria-labelledby="h-faq"><h2 id="h-faq">Preguntas frecuentes</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)}</section>'


def banda(t, d, texto, href):
    return f'<div class="banda grano rise"><div><b>{t}</b><span>{d}</span></div>{btn(texto, href, "claro")}</div>'


def encabezado(etiqueta, h1, gris, sub, acciones, lado=""):
    texto = f'''{etiqueta}
    <h1>{h1} <span class="gris">{gris}</span></h1>
    <p class="sub">{sub}</p>
    <div class="acts">{acciones}</div>'''
    cuerpo = f'<div class="cabeza-dos"><div>{texto}</div>{lado}</div>' if lado else texto
    return f'''<section class="cabeza">
  <div class="wrap">
    {cuerpo}
  </div>
</section>'''


def tarjetas_home():
    L = LINEAS
    home = [("go", "go-main", "pixi en el celular: la caja del día", "Llega en Q2 2027"),
            ("corporate", "corp-portada", "incor en el celular: ventas del mes y mensaje de Gerencia", "Próximamente"),
            ("stock", "stock-inicio", "abas en el celular: valor en bodega y productos por atender", "Próximamente")]
    return "".join(f'''<a class="prod {k} rise" href="{url(k)}">
        <div class="prod-vis">{telefono(img, alt)}{charm(k)}</div>
        <div class="prod-txt">{plogo(k)}<h3>{L[k]['lema']}</h3><p>{L[k]['corto']}</p><span class="prod-pie"><b>{precio}</b><span class="flecha">Conocer</span></span></div>
      </a>''' for k, img, alt, precio in home)


def cita(bio=""):
    """La frase del fundador como statement, con su foto pequeña y redonda."""
    return f'''<div class="wrap cita rise">
    {tag('Fundador')}
    <blockquote>«Lo que no se mide no se gestiona, y lo que no se gestiona no se controla.»</blockquote>
    <p class="firma"><img src="img/christian.jpg" alt="" width="720" height="720" loading="lazy"><span><b>Christian Sandoval-Alvarado</b>Founder &amp; COO · AEY</span></p>
    {bio}
  </div>'''


# ---------- Inicio ----------
def inicio():
    palabras = "Su empresa no necesita que alguien lo haga todo. Necesita que todo funcione como un mismo sistema: procesos definidos, responsables claros y espacio para crecer."
    revela = " ".join(f'<span style="--i:{i}">{w}</span>' for i, w in enumerate(palabras.split()))
    cuerpo = f'''<section class="apertura" aria-label="Engineering Business Success.">
  <div class="luz" aria-hidden="true"></div>
  <h1>Engineering<br>Business Success.</h1>
  <button class="pausa" type="button" aria-label="Pausar la animación" aria-pressed="false"><span></span></button>
  <a class="bajar" href="#series" aria-label="Bajar a las series">↓</a>
</section>

<section class="go-llega" aria-labelledby="h-go">
  <div class="wrap">
    <p class="go-cuando">Llega en el segundo trimestre de 2027</p>
    <h2 id="h-go">{plogo('go')}</h2>
    <p class="go-lema">Lo simple, bien hecho.</p>
    <p class="go-txt">Ventas y stock de su tienda, desde el celular. Nuestro primer lanzamiento.</p>
    <div class="acts">{btn('Conocer pixi', 'pixi.html', '')}{btn('Avíseme cuando salga', contacto('Hola AEY, quiero saber cuándo sale pixi.'), 'borde')}</div>
    <div class="go-tel">{telefono('go-main', 'pixi en el celular: la caja del día')}</div>
    <p class="go-resto">incor, abas e inbis: próximamente.</p>
  </div>
</section>

<section class="series-full" id="series" aria-label="Las dos series de AEY">
  <a class="mitad home" href="home.html">
    <p class="tag">Serie Home · micro y pequeña empresa</p>
    <h2>El terno hecho.</h2>
    <p class="mitad-txt">pixi, incor y abas vienen listos, por suscripción. Les ajustamos las mangas y el ancho, y arrancan en días.</p>
    <span class="serie-logos">{plogo('go')}{plogo('corporate')}{plogo('stock')}</span>
    <span class="flecha">Ver la serie Home</span>
  </a>
  <a class="mitad pro grano" href="professional.html">
    <p class="tag claro">Serie Professional · mediana empresa</p>
    <h2>Para crecer en grande.</h2>
    <p class="mitad-txt">inbis une inventario y administración de todas sus sedes en un solo sistema. Y si necesita algo único, AEY sastre lo hace a su medida.</p>
    <span class="serie-logos">{plogo('inbis', True)}{plogo('sastre', True)}</span>
    <span class="flecha">Conocer la serie Professional</span>
  </a>
</section>

<section class="manifiesto" aria-label="Quiénes somos">
  <div class="wrap"><p class="revela">{revela}</p></div>
</section>

<section class="sec terno" aria-labelledby="h-plat">
  <div class="wrap">
    <div class="titulo">{tag('Serie Home · suscripción')}<h2 id="h-plat">El terno hecho. <span class="gris">Para la micro y pequeña empresa, listo para usar.</span></h2></div>
    <div class="prods">{tarjetas_home()}</div>
  </div>
</section>

<section class="pantallas grano" aria-label="inbis en uso">
  <div class="wrap">
    <div class="pant-txt rise"><p class="pant-logo">{plogo('inbis')}</p><h2>Una sola intranet. <span class="gris">Cada cargo ve lo suyo.</span></h2><p>inbis reúne el inventario, la administración, los comunicados y los documentos de todas sus sedes en un solo lugar, con la marca de su empresa.</p>{btn('Conocer inbis', 'professional.html#inbis', 'claro')}</div>
    <div class="rise">{maqueta("pro-escritorio", "inbis en la computadora: intranet con el comunicado del día, sus sistemas y la agenda", "pro-inicio", "inbis en el celular: comunicados por confirmar y acceso a sus sistemas", "tel-angulo")}</div>
  </div>
</section>

<section class="sec" id="servicios">
  <div class="wrap">
    <div class="titulo">{tag('Qué hacemos')}<h2>Todo lo que su gestión necesita. <span class="gris">De un sistema listo a uno hecho para usted.</span></h2></div>
    <div class="tres">
      {panel('Sistemas listos', 'Ventas desde el celular, inventario y ERP corporativo, por suscripción: la serie Home, para la micro y pequeña empresa.', '<span class="num">01</span>')}
      {panel('Para la empresa que crece', 'inbis para medianas empresas y cadenas; AEY sastre, intranet y ERP a medida: la serie Professional.', '<span class="num">02</span>')}
      {panel('Implementación', 'Procesos definidos y responsables claros: configuramos, cargamos sus datos y dejamos a su equipo trabajando.', '<span class="num">03</span>')}
      {panel('Capacitación', 'Sesiones para que cada cargo use lo suyo con confianza.', '<span class="num">04</span>')}
      {panel('Acompañamiento', 'Soporte con nombre y apellido.', '<span class="num">05</span>')}
      {panel('Cifras con su periodo', 'Cada número dice qué mide, de qué fecha a qué fecha y de dónde sale.', '<span class="num">06</span>')}
    </div>
  </div>
</section>

<section class="sec" id="nosotros">
  {cita(btn('Conozca AEY', 'nosotros.html', 'borde'))}
</section>

<section class="sec contacto gris-fondo" id="contacto">
  <div class="wrap">
    <div>
      {tag('Contacto')}
      <h2>Hablemos de su negocio. <span class="gris">Le respondemos con un número, no con un folleto.</span></h2>
      <div class="acts">{btn(ICON['correo'] + CORREO, 'mailto:' + CORREO, '')}</div>
    </div>
    <form class="lead" novalidate>
      <h3>Le escribimos nosotros</h3>
      <label>Nombre<input name="nombre" autocomplete="name" required maxlength="80"></label>
      <label>Empresa o negocio<input name="empresa" autocomplete="organization" maxlength="100"></label>
      <label>Correo o teléfono<input name="contacto" autocomplete="email" required maxlength="100" inputmode="text"></label>
      <label>¿Qué le interesa?<select name="solucion"><option>pixi</option><option>incor</option><option>abas</option><option>inbis</option><option>AEY sastre</option><option>Aún no sé</option></select></label>
      <label>Cuéntenos de su negocio<textarea name="mensaje" maxlength="1000"></textarea></label>
      <input class="hp" name="sitio" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">Enviar mis datos</button>
      <p class="ok" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>'''
    return documento("index", "AEY Enterprise Solutions · Engineering Business Success.",
                     "Sistemas de gestión en dos series: AEY Home (pixi, incor y abas, por suscripción) y AEY Professional (inbis y AEY sastre, para la mediana empresa).", cuerpo)


# ---------- Serie Home ----------
def home():
    tarjetas = tarjetas_home()
    cuerpo = f'''{encabezado(f'<p class="tag">{plogo("home")} · suscripción</p>', 'El terno hecho.', 'Para la micro y pequeña empresa.',
                 'pixi, incor y abas vienen listos para la despensa, el local o la empresa con pocas sedes. Le ajustamos las mangas y el ancho: configuramos, cargamos sus datos y le enseñamos a usarlo. pixi llega en el segundo trimestre de 2027; incor y abas, próximamente.',
                 btn('Avíseme cuando salgan', contacto('Hola AEY, quiero saber cuándo salen los sistemas de la serie Home.')) + btn('Ver precios', '#precios', 'borde'))}
<section class="sec">
  <div class="wrap">
    <div class="prods">{tarjetas}</div>
  </div>
</section>
<section class="sec gris-fondo" id="precios">
  <div class="wrap">
    <div class="titulo">{tag('Precios')}<h2>Una mensualidad clara. <span class="gris">Más una implementación baja; pixi no la tiene.</span></h2>{charm('grafica', 'charm charm-titulo')}</div>
    <div class="precios tres-col">{''.join(precio_card(k) for k in ORDEN)}</div>
    <p class="fino">En dólares, más impuestos de ley. Detalle completo en <a href="precios.html">Precios</a>.</p>
    {banda('¿Su empresa tiene varias sedes?', 'Eso es la serie Professional: inbis une todo en un solo sistema, y AEY sastre lo hace a su medida.', 'Conocer la serie Professional', 'professional.html')}
  </div>
</section>'''
    return documento("home", "AEY Home · pixi, incor y abas", "Serie AEY Home: pixi, incor y abas, listos para usar por suscripción, para la micro y pequeña empresa.", cuerpo)


# ---------- Productos de la serie Home ----------
# AEY Go lleva su propio tema (el de la app): celular en la portada y un charm por función.
GO_LADO = f'<div class="go-lado">{telefono("go-main", "pixi en el celular: la caja del día con lo vendido hoy")}{charm("go", "charm c1")}{charm("stock", "charm c2")}{charm("encebollado", "charm c3")}{charm("billete", "charm c4")}</div>'
GO_ICONOS = ["recibo", "stock", "campana", "billete", "camion", "go"]
TITULOS = {"corporate": f'<div class="titulo corp-t">{tag("Qué hace")}<h2>Seis funciones. <span class="gris">Una sola empresa, en orden.</span></h2></div>',
           "stock": f'<div class="titulo corp-t">{tag("Qué hace")}<h2>Seis funciones. <span class="gris">Cada unidad, en su lugar.</span></h2></div>'}
LADO = {"go": GO_LADO}


# pixi presenta cada función como una escena: texto grande y el celular con sus pantallas, que se van pasando solas.
# (charm, rótulo, titular, gris, texto, capturas, alt de la primera, equipo)
ESCENAS_GO = [
    ("recibo", "Vender", "Toque, cobre, listo.", "Una venta en tres pasos.",
     "Elija los productos o escriba un monto suelto, cobre en efectivo o por transferencia y mande el recibo por WhatsApp.",
     ["go-vender", "go-rapida", "go-recibo"], "pixi: nueva venta, monto suelto y venta lista con su recibo", "tel"),
    ("billete", "Fiado", "El fiado, sin cuaderno.", "Sepa quién le debe y cuánto.",
     "Venda al fiado con un toque. pixi junta lo que debe cada cliente y, cuando le paga, lo cobra en efectivo o por transferencia y entra a la caja del día.",
     ["go-fiado"], "pixi: quién le debe y cuánto, con el botón para cobrar", "tel estrella"),
    ("grafica", "Meta", "Póngase una meta. Y llegue.", "pixi le dice cuánto le falta.",
     "Una meta para el día y otra para el mes. Cada venta mueve el medidor, y el informe le muestra los días que la cumplió.",
     ["go-meta"], "pixi: la meta de hoy y la del mes, con lo que falta para llegar", "tel estrella"),
    ("encebollado", "Comedores y huecas", "Usted cocina. pixi saca las cuentas.", "De la olla al plato.",
     "Dígale cuánto rinde su olla y con qué la hace: pixi calcula el costo y la ganancia de cada porción, descuenta los ingredientes al cocinar y le avisa cuándo comprar.",
     ["go-preparado", "go-cocina", "go-insumos"], "pixi en un comedor: la receta de la olla de encebollado, con el costo por porción y la ganancia por plato", "tel"),
    ("stock", "Stock", "El stock se cuida solo.", "Cada venta lo descuenta.",
     "Vea qué tiene, cuánto vale a precio de costo y qué está por acabarse, con un botón para comprarlo.",
     ["go-stock"], "pixi: stock con el valor a precio de costo y los productos por reponer", "tel"),
    ("campana", "Avisos", "Le avisa antes de que se acabe.", "Y cuando pasa algo fuera de lo común.",
     "Productos bajo el mínimo, ventas grandes y compras guardadas, en un solo lugar.",
     ["go-avisos"], "pixi: avisos de productos por acabarse y de una venta grande", "tel"),
    ("billete", "Caja e informe", "¿Cuánto vendí hoy?", "La respuesta, apenas abre.",
     "La caja del día por efectivo y transferencia, y la semana con lo que más se vende. Sin sumar a mano.",
     ["go-main", "go-semana"], "pixi: la caja del día y el informe de la semana", "tel"),
    ("camion", "Compras", "Anote lo que compra.", "Y a quién se lo compra.",
     "Registre la compra y cómo la pagó: el stock sube solo al guardarla.",
     ["go-compras"], "pixi: nueva compra a un proveedor", "tel"),
    ("go", "En la computadora", "Y en pantalla grande, también.", "La misma cuenta, sin instalar nada.",
     "Hecho para el celular. Si tiene computadora, abra pixi en el navegador y siga donde se quedó.",
     ["go-escritorio-inicio"], "pixi en la computadora: la caja del día, la semana y las últimas ventas", "laptop"),
]


def escenas_go():
    def equipo(caps, alt, tipo):
        tipo = tipo.split()[0]
        figs = "".join(_equipo(f"{'phone ' if tipo == 'tel' else 'equipo '}{tipo}", c, tipo, alt if i == 0 else "") for i, c in enumerate(caps))
        return f'<div class="pase n{len(caps)}">{figs}</div>'
    return "".join(f'''<article class="escena {tipo} rise">
      <div class="esc-txt">{charm(ico, "ico")}<p class="esc-rot">{rot}{"<span>Lo mejor de pixi</span>" if "estrella" in tipo else ""}</p><h2>{t} <span class="gris">{g}</span></h2><p>{p}</p></div>
      {equipo(caps, alt, tipo)}</article>''' for ico, rot, t, g, p, caps, alt, tipo in ESCENAS_GO)


def extra_panel(clave, i):
    if clave == "go":
        return charm(GO_ICONOS[i], 'ico')
    return f'<span class="num">{i + 1:02d}</span>' if clave in ("corporate", "stock") else ""


def linea(clave):
    l = LINEAS[clave]
    otras = [k for k in ORDEN if k != clave]
    cuerpo = f'''{encabezado(f'<p class="tag">{plogo(clave)} · {"Llega en Q2 2027" if clave == "go" else "Próximamente"}</p>', l['lema_html'] if clave in ("corporate", "stock") else l['lema'], '', l['sub'],
                 btn(l['cta'], contacto(l['cta_msg'])) + btn('Agendar una demostración', contacto('Hola AEY, quiero una demostración de ' + l['nombre'] + '.'), 'borde'),
                 LADO.get(clave, ""))}
<section class="sec">
  <div class="wrap">
    <div class="vitrina {clave} rise">{maqueta(*l['capturas'])}{charm(clave)}</div>
    {TITULOS.get(clave, "")}
    {f'<div class="escenas">{escenas_go()}</div>' if clave == "go" else f'<div class="tres">{"".join(panel(t, d, extra_panel(clave, i)) for i, (t, d) in enumerate(l["feats"]))}</div>'}
    {planes(clave) if clave in ("corporate", "stock") else ""}
    {banda(l['precio'], l['precio_det'] + (' Más impuestos de ley.' if '$' in l['precio'] else ''), l['precio_cta'], contacto(l['precio_msg']))}
    {faq(l['faq'])}
    <div class="otras"><span>Otras soluciones</span>{''.join(f'<a href="{url(k)}">{plogo(k)}</a>' for k in otras)}<a href="professional.html#inbis">{plogo('inbis')}</a><a href="professional.html#sastre">{plogo('sastre')}</a></div>
  </div>
</section>'''
    return documento(clave, f"{l['nombre']} · {l['lema']}", l["sub"], cuerpo)


# ---------- Professional ----------
def professional():
    inbis = [("Inventario de todas sus sedes", "Lo de abas, para toda la empresa: bodegas, lotes, despachos y reposición, con el total del grupo."),
             ("Administración centralizada", "Lo de incor, en un solo lugar: cierres, finanzas, personal y pendientes de cada sede."),
             ("Una intranet para todos", "Comunicados, directorio, documentos y capacitación: cada cargo entra y ve lo suyo."),
             ("Con su marca", "Su logo y sus colores al frente. AEY firma discreto."),
             ("Más ajustes que la serie Home", "Cargos, flujos y reportes se configuran para su operación. ¿Necesita un módulo nuevo? Lo cotizamos aparte."),
             ("Licencia renovable", "Un contrato a largo plazo, con soporte y actualizaciones.")]
    sastre = [("Intranet a medida", "La casa digital de su empresa, pensada desde su organigrama y sus procesos."),
              ("ERP a medida", "Inventario, administración y los procesos propios de su industria, diseñados desde cero."),
              ("Para una operación única", "Cuando su operación no se parece a ninguna otra, el sistema se piensa desde cero para ella.")]
    pasos = [("Levantamiento", "Entendemos su operación y estimamos el trabajo."), ("Diseño", "Le mostramos las pantallas, con su marca, antes de construirlas."),
             ("Construcción", "Avances que usted prueba por etapas."), ("Entrega", "Puesta en marcha, capacitación y soporte.")]
    cuerpo = f'''{encabezado(f'<p class="tag">{plogo("professional")} · mediana empresa</p>', 'Para la empresa que ya creció.', 'Varias sedes, un solo sistema.',
                 'Para medianas empresas y cadenas con una operación compleja y varias sedes. inbis une inventario y administración en un solo sistema; AEY sastre hace su intranet y su ERP a la medida.',
                 btn('Conversar sobre mi empresa', contacto('Hola AEY, quiero conversar sobre la serie AEY Professional.')) + btn('Conocer inbis', '#inbis', 'borde'))}
<section class="sec" id="inbis">
  <div class="wrap">
    <div class="vitrina professional rise">{charm("professional")}{maqueta("pro-escritorio", "inbis en la computadora: intranet con el comunicado del día, sus sistemas y la agenda", "pro-inicio", "inbis en el celular: comunicados por confirmar y acceso a sus sistemas")}</div>
    <div class="titulo">{tag(plogo('inbis') + ' · licencia renovable')}<h2>Todo su negocio, en un solo sistema. <span class="gris">incor y abas, unidos para muchas sedes.</span></h2></div>
    <div class="tres">{''.join(panel(t, d) for t, d in inbis)}</div>
    {banda('¿Conversamos sobre su empresa?', 'Le mostramos inbis con datos parecidos a los suyos.', 'Agendar una demostración', contacto('Hola AEY, quiero una demostración de inbis.'))}
  </div>
</section>
<section class="sec gris-fondo" id="sastre">
  <div class="wrap">
    <div class="titulo">{tag(plogo('sastre') + ' · a medida')}<h2>Hecho a su medida. <span class="gris">Cuando su empresa necesita algo que todavía no existe.</span></h2></div>
    <div class="tres">{''.join(panel(t, d) for t, d in sastre)}</div>
    <ol class="pasos">{''.join(f'<li class="rise"><b>{i:02d}</b><strong>{t}</strong><span>{d}</span></li>' for i, (t, d) in enumerate(pasos, 1))}</ol>
    {tabla_modos()}
    {banda('¿Tiene un proyecto en mente?', 'Cuéntenos qué necesita y le decimos cómo lo haríamos.', 'Conversar mi proyecto', contacto('Hola AEY, quiero conversar sobre un proyecto con AEY sastre.'))}
  </div>
</section>'''
    return documento("professional", "AEY Professional · inbis y AEY sastre",
                     "Serie AEY Professional para la mediana empresa: inbis, un solo sistema de inventario y administración para varias sedes, y AEY sastre, intranet y ERP a la medida.", cuerpo)


# ---------- Precios ----------
def precios():
    preguntas = [("¿Qué es la implementación?", "Configurar el sistema para su empresa, cargar sus productos, usuarios y datos iniciales, y enseñarle a usarlo. pixi no tiene implementación. incor y abas tendrán su precio al lanzamiento."),
                 ("¿Cuánto cuestan inbis y AEY sastre?", "Depende de sus sedes y de lo que necesite. Le enviamos una cotización por correo."),
                 ("¿Puedo pasar de la serie Home a inbis?", "Sí. Lo que ya tiene en incor o abas sirve de punto de partida, y sus datos se mantienen."),
                 ("¿AEY reemplaza mi sistema contable o de facturación?", "incor sí: emite facturas electrónicas y lleva la contabilidad, la nómina y las declaraciones del SRI. pixi y abas ordenan ventas e inventario, y se conectan con incor."),
                 ("¿Hay permanencia en la serie Home?", "No. La suscripción se paga mes a mes."),
                 ("¿Los precios incluyen impuestos?", "No. Son más impuestos de ley.")]
    cuerpo = f'''{encabezado(tag('Precios'), 'Tarifas claras.', 'Lo que ve es lo que paga.',
                 'Dos series que no se mezclan. AEY Home es un terno hecho, por suscripción, para la micro y pequeña empresa. AEY Professional es para la mediana: inbis, con licencia renovable, y AEY sastre, a la medida. pixi llega en el segundo trimestre de 2027; el resto, próximamente.',
                 btn('Serie Home', '#suscripcion') + btn('Serie Professional', '#licencia', 'borde'))}
<section class="sec" id="suscripcion">
  <div class="wrap">
    <div class="titulo">{tag(plogo('home') + ' · suscripción')}<h2>Listo para usar. <span class="gris">Configuramos, cargamos sus datos y le enseñamos a usarlo.</span></h2></div>
    <div class="precios tres-col">{''.join(precio_card(k) for k in ORDEN)}</div>
  </div>
</section>
<section class="sec gris-fondo" id="licencia">
  <div class="wrap">
    <div class="titulo">{tag(plogo('professional') + ' · mediana empresa')}<h2>Según su empresa. <span class="gris">inbis y AEY sastre se cotizan según sus sedes y lo que necesite.</span></h2></div>
    <div class="precios tres-col">{''.join(precio_card(k) for k in ("inbis", "sastre"))}</div>
    {tabla_modos()}
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="tres">
      {panel('Desarrollo adicional', 'Para lo que se sume después.', '<p class="monto">$35<small>la hora</small></p>')}
      {panel('Capacitación adicional', 'Para su equipo, cuantas necesite.', '<p class="monto">$60<small>por sesión</small></p>')}
      {panel('Fuera de Guayaquil', 'Visitas con viáticos. La migración de datos complejos se cotiza aparte.', '<p class="monto">+ viáticos<small>por visita</small></p>')}
    </div>
    <p class="fino">Precios en dólares de los Estados Unidos de América, más impuestos de ley. El costo de Google Workspace, si lo tiene, lo paga su empresa.</p>
    {faq(preguntas)}
    {banda('Pida su cotización', 'Le respondemos con un número, no con un folleto.', 'Pedir cotización', contacto('Hola AEY, quiero una cotización.'))}
  </div>
</section>'''
    return documento("precios", "Precios · AEY Enterprise Solutions",
                     "Precios de AEY: serie Home por suscripción (pixi $19; incor y abas, próximamente) y serie Professional (inbis y AEY sastre) por cotización.", cuerpo)


# ---------- Nosotros ----------
# (nombre, cargo, foto en img/equipo/ o None: sin foto va el retrato ilustrado sobre el celeste de AEY)
EQUIPO_AEY = [
    ("Christian N. Sandoval Alvarado", "Founder &amp; Vice President, Operations", "Chief Operating Officer (COO)", "sandoval",
     "Dirige las operaciones del negocio, la estrategia de producto y el desarrollo organizacional. Supervisa la concepción, el diseño y la implementación de los productos y soluciones de AEY.",
     ["Estrategia y gestión de producto", "Operaciones y arquitectura de procesos", "Diseño de producto (UX/UI)", "Experiencia del cliente (CX)",
      "Estrategia y desarrollo corporativo", "Gestión e implementación de proyectos", "Estrategia de marca y comunicación corporativa"]),
    ("Jay Raul L. Guerrero", "Vice President, Commercial &amp; Marketing", "Chief Commercial Officer (CCO)", "luzuriaga",
     "Dirige la estrategia comercial, el desarrollo de negocios y la relación con los clientes. Impulsa la expansión a nuevos mercados y establece alianzas estratégicas.",
     ["Estrategia y desarrollo comercial", "Desarrollo de negocios", "Ventas y crecimiento de ingresos", "Relación con clientes y gestión de cuentas",
      "Estrategia de marketing", "Alianzas estratégicas", "Investigación y expansión de mercados"]),
    ("Lucas Ordoñez", "Vice President, Software Engineering", "Chief Technology Officer (CTO)", None,
     "Dirige la ingeniería y el desarrollo tecnológico de las soluciones de AEY. Supervisa la arquitectura técnica, la infraestructura y los procesos de ingeniería que sostienen sus productos.",
     ["Ingeniería y desarrollo de software", "Arquitectura de software", "Infraestructura en la nube y administración de sistemas", "DevOps y despliegue",
      "Ciberseguridad y gestión de datos", "Integración de sistemas", "Investigación y desarrollo técnico"]),
]


def miembro(n, vp, sigla, foto, texto, areas):
    img = (f'<img src="img/equipo/{foto}.jpg" alt="{n}" width="480" height="480" loading="lazy">' if foto
           else '<img src="charms/retrato.svg" alt="" width="200" height="200" loading="lazy">')
    lista = "".join(f"<li>{x}</li>" for x in areas)
    return (f'<div class="panel miembro rise"><div class="m-cab"><div><h3>{n}</h3><p class="cargo">{vp}</p><p class="sigla">{sigla}</p></div><span class="retrato">{img}</span></div>'
            f'<p class="m-texto">{texto}</p><details class="m-areas"><summary>Ver responsabilidades</summary><p class="m-tit">Áreas de responsabilidad</p><ul>{lista}</ul></details></div>')

def nosotros():
    principios = [("Del Excel al sistema", "No miramos sus cifras: miramos su operación. Lo que hoy se copia a mano en Excel pasa a formularios y documentos que se generan solos: menos fricción, menos errores, y cada dato queda medido y convertido en estadística."),
                  ("Diseñar para quien lo usa", "La cajera, la bodega y la gerente ven lo suyo, con botones que dicen lo que hacen."),
                  ("Lo simple, bien hecho", "Pocas pantallas, claras, que su equipo entiende el primer día."),
                  ("Sus datos son suyos", "Viven en la cuenta de Google de su empresa. Si un día se va, se los lleva."),
                  ("Cerca de usted", "Soporte con nombre y apellido, esté donde esté."),
                  ("Crecer por etapas", "Empiece con lo que necesita hoy; el resto se suma cuando haga falta."),
                  ("Del incendio al proceso", "Lo que hoy se resuelve como contingencia queda ordenado en un proceso, con responsable y seguimiento.")]
    bio = '<div class="bios"><p class="bio">Diseña soluciones de gestión con una mirada transversal: los números, los procesos y las personas que hacen el trabajo todos los días. Antes de escribir una sola pantalla, se sienta a entender cómo funciona la operación: qué entra, qué sale, quién decide y dónde se pierde el tiempo.</p><p class="bio">Piensa la gestión como la transmisión de un motor: recibe la dirección, la reparte entre las áreas y la convierte en ejecución coordinada. Su meta es que cada empresa pase de apagar incendios a trabajar con procesos, responsables y seguimiento.</p></div>'
    cuerpo = f'''{encabezado(tag('Nosotros'), 'Somos AEY.', 'Ingeniería aplicada a que su negocio funcione.',
                 'AEY Enterprise Management Solutions diseña sistemas de gestión para empresas, emprendimientos y la economía popular y solidaria.',
                 btn('Escribirnos', contacto('Hola AEY, quiero conversar sobre mi empresa.')), '<div class="cuadro grano"><img src="logos/aey-isotipo-blanco.png" alt="" width="1162" height="496" loading="lazy"><p>The Business Engineering Company</p></div>')}
<section class="sec orgullo-sec">
  <div class="wrap">
    <div class="orgullo grano rise">
      <div class="orgullo-txt"><h2>Orgullosamente guayaquileños. <span class="gris">Nacimos aquí y trabajamos con empresas de cualquier lugar.</span></h2></div>
      <div class="orgullo-charms" aria-hidden="true">{charm("guayaquil", "ch ch-bandera")}{charm("iguana", "ch ch-iguana")}{charm("faro", "ch ch-faro")}{charm("encebollado", "ch ch-enceb")}</div>
    </div>
  </div>
</section>
<section class="sec">
  {cita(bio)}
</section>
<section class="sec gris-fondo">
  <div class="wrap">
    <div class="titulo">{tag('Dirección ejecutiva')}<h2>Tres vicepresidencias. <span class="gris">Una misma visión.</span></h2><p class="t-intro">AEY funciona con una estructura de liderazgo colaborativa, formada por tres vicepresidencias equivalentes. Cada una dirige un área distinta de la organización y juntas reúnen estrategia de negocio, desarrollo de producto, ingeniería tecnológica y crecimiento comercial.</p></div>
    <div class="tres">{''.join(miembro(*m) for m in EQUIPO_AEY)}</div>
    <div class="modelo rise">
      <div>{tag('Un modelo de liderazgo colaborativo')}<h3>Tres mandatos distintos. <span>Una sola dirección.</span></h3><p class="lema-modelo">Engineering Business Success.</p></div>
      <div><p>La estructura ejecutiva de AEY se basa en la autonomía funcional, la responsabilidad compartida y las decisiones colectivas.</p><p>Cada vicepresidencia lidera su área y aporta a la dirección estratégica de la empresa. Las tres trabajan como pares: no hay una presidencia ni un director ejecutivo por encima de ellas.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="titulo">{tag('Cómo pensamos')}<h2>Que su empresa no dependa de esfuerzos individuales. <span class="gris">Así diseñamos cada sistema.</span></h2></div>
    <div class="principios">{''.join(panel(t, d, f'<span class="num">{i:02d}</span>', 'p-ancho' if i == 1 else '') for i, (t, d) in enumerate(principios, 1))}</div>
    <div class="cierre">{banda('Hablemos de su negocio', 'Cuéntenos qué quiere ordenar y le decimos cómo.', 'Escribirnos', contacto('Hola AEY, quiero conversar sobre mi empresa.'))}</div>
  </div>
</section>'''
    return documento("nosotros", "Nosotros · AEY Enterprise Solutions",
                     "AEY, The Business Engineering Company, fundada en Guayaquil por Christian N. Sandoval Alvarado: sistemas de gestión para empresas y emprendimientos.", cuerpo)


# ---------- Inglés: /en/ se arma de las páginas en español con en.json (español → inglés) ----------
SITIO = "https://sandoalva.github.io/aey/"
PAGINAS = ["index", "home", "pixi", "incor", "abas", "professional", "precios", "nosotros"]
EN = json.loads((AQUI / "en.json").read_text(encoding="utf-8"))
FALTAN = {}


def _t(texto):
    k = " ".join(texto.split())
    if k in EN:
        return EN[k]
    if re.search(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]", k):
        FALTAN[k] = ""
    return texto


def _texto(m):
    t = m.group(1)
    if not t.strip():
        return m.group(0)
    lead, trail = t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
    return ">" + lead + _t(t) + trail + "<"


def _revela(m):
    palabras = _t(" ".join(re.findall(r'<span style="--i:\d+">(.*?)</span>', m.group(2)))).split()
    return m.group(1) + " ".join(f'<span style="--i:{i}">{w}</span>' for i, w in enumerate(palabras)) + "</p>"


def _enlace(nombre):
    def f(m):
        pag, msj, ancla = m.group(1), m.group(2), m.group(3) or ""
        if pag is None:
            return f'href="en/{nombre}.html{ancla}"'
        q = f"?mensaje={quote(_t(unquote(msj)))}" if msj else ""
        return f'href="en/{pag}.html{q}{ancla}"'
    return f


def idiomas(nombre, html):
    """Devuelve (español, inglés) de una página: selector de idioma en el pie y enlaces hreflang."""
    alt = (f'<link rel="alternate" hreflang="es" href="{SITIO}{nombre}.html">\n'
           f'<link rel="alternate" hreflang="en" href="{SITIO}en/{nombre}.html">\n</head>')
    html = html.replace("</head>", alt, 1)
    es = html.replace('<a class="idioma" href="#idioma">IDIOMA</a>',
                      f'<a class="idioma" href="en/{nombre}.html" hreflang="en" lang="en">{ICON["globo"]}English</a>')
    en = html.replace('<a class="idioma" href="#idioma">IDIOMA</a>',
                      f'<a class="idioma" href="{nombre}.html" hreflang="es" lang="es">{ICON["globo"]}Español</a>')
    en = en.replace('<html lang="es">', '<html lang="en">', 1).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">', 1)
    en = re.sub(r'(<p class="revela">)(.*?)</p>', _revela, en, flags=re.S)
    partes = re.split(r"(<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<a class=\"idioma\".*?</a>|<p class=\"revela\">.*?</p>)", en, flags=re.S)
    for i in range(0, len(partes), 2):
        x = partes[i]
        x = re.sub(r'(<meta (?:name="(?:description|claude:search)"|property="og:(?:title|description)") content=")([^"]*)"',
                   lambda m: m.group(1) + _t(m.group(2)) + '"', x)
        x = re.sub(r'\b(alt|aria-label|placeholder|title)="([^"]+)"', lambda m: f'{m.group(1)}="{_t(m.group(2))}"', x)
        x = re.sub(r">([^<>]*)<", _texto, x)
        x = re.sub(r'href="(?:(' + "|".join(PAGINAS) + r')\.html(?:\?mensaje=([^#"]*))?)?(#[^"]*)?"', _enlace(nombre), x)
        partes[i] = x
    return es, "".join(partes)


def guardar(nombre, html):
    es, en = idiomas(nombre, html)
    (AQUI / f"{nombre}.html").write_text(es, encoding="utf-8")
    (AQUI / "en").mkdir(exist_ok=True)
    (AQUI / "en" / f"{nombre}.html").write_text(en, encoding="utf-8")


if __name__ == "__main__":
    guardar("index", inicio())
    for k in LINEAS:
        guardar(URL.get(k, k), linea(k))
        # la dirección vieja (go.html, stock.html…) manda a la nueva, para no romper enlaces ya compartidos
        (AQUI / f"{k}.html").write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>{URL[k]}</title><link rel="canonical" href="{url(k)}"><meta http-equiv="refresh" content="0; url={url(k)}"><script>location.replace("{url(k)}" + location.hash)</script><a href="{url(k)}">{URL[k]}</a>', encoding="utf-8")
    for nombre, f in (("home", home), ("professional", professional), ("precios", precios), ("nosotros", nosotros)):
        guardar(nombre, f())
    (AQUI / "interno-fuente" / "en-faltan.json").unlink(missing_ok=True)
    if FALTAN:
        (AQUI / "interno-fuente" / "en-faltan.json").write_text(json.dumps(FALTAN, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Aviso: {len(FALTAN)} textos sin inglés (interno-fuente/en-faltan.json)")
    print("Listo: index, home, pixi, incor, abas, professional, precios, nosotros (español y /en/)")
