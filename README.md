# AEY Enterprise Solutions · sitio web

Sitio de ventas de AEY: **The Business Engineering Company.** Portada, AEY Stock, AEY Corporate y AEY Go, con precios, preguntas frecuentes y contacto por WhatsApp (099 537 0855).

Mismo modo de trabajo que TrustCare: la página pública vive en GitHub Pages y la parte de Google (Apps Script + una hoja de cálculo propia) recibe los datos.

| Parte | Dónde | Qué hace |
|---|---|---|
| Sitio | GitHub Pages (`index.html`, `stock.html`, `corporate.html`, `go.html`) | Páginas estáticas, rápidas y que Google puede indexar. |
| Formulario | Apps Script (`apps-script/`) | Guarda cada solicitud en la hoja «AEY · Solicitudes del sitio web» y avisa por correo. |

Si el formulario aún no tiene implementación (`ENDPOINT` vacío en `js/aey.js`), abre WhatsApp con los datos ya escritos: nunca se pierde un contacto.

## Editar

Los textos están en `build.py` (una sola cabecera y un solo pie para las cuatro páginas). Después de cambiar algo:

```
python3 build.py
```

Estilos en `css/aey.css`; comportamiento (filtros, suscripción o licencia, formulario) en `js/aey.js`.

## Ver en local

```
node dev-server.mjs
```

y abrir http://localhost:8795.

## Publicar

1. **Formulario (Apps Script):** `cd apps-script && clasp create --type webapp --title "AEY · Sitio web" && clasp push && clasp deploy`. Abrir el editor, ejecutar `probar` una vez para autorizar y crear la hoja. Copiar la URL `/exec` de la implementación en `ENDPOINT` de `js/aey.js`. Si la URL responde «Acceso denegado», crear la implementación desde el editor (Implementar → Nueva implementación → Aplicación web → Cualquier usuario): la creada con `clasp deploy` puede quedar sin acceso público.
2. **Sitio (GitHub Pages):** subir esta carpeta a un repositorio y activar Pages en la rama `main`, carpeta raíz.

Precios en dólares, más impuestos de ley.

© 2026 Christian N. Sandoval Alvarado, con el nombre comercial AEY Enterprise Management Solutions.
