// Servidor local para ver el sitio: node aey-web/dev-server.mjs → http://localhost:8795
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
const raiz = new URL('.', import.meta.url).pathname;
const tipos = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml' };
createServer(async (req, res) => {
  let ruta = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)).replace(/^(\.\.[/\\])+/, '');
  if (ruta.endsWith('/')) ruta += 'index.html';
  try { const f = await readFile(join(raiz, ruta)); res.writeHead(200, { 'content-type': tipos[extname(ruta)] || 'application/octet-stream' }); res.end(f); }
  catch { res.writeHead(404); res.end('No encontrado'); }
}).listen(8795, () => console.log('AEY en http://localhost:8795'));
