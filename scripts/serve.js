// Tiny static server for previews and tests. Behaves like GitHub Pages: folder
// URLs serve index.html and unknown paths serve 404.html with a 404 status.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { dirname, extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';
import { fill, NAME } from './resume.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const types = {
  '.html': 'text/html; charset=utf-8', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml',
  '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.ico': 'image/x-icon', '.woff2': 'font/woff2',
};

export function serve(port = 0) {
  const server = createServer(async (req, res) => {
    let path;
    try { path = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)); } catch { path = '/404.html'; }
    if (path.endsWith('/')) path += 'index.html';
    try {
      let body = await readFile(join(root, path));
      if (path === '/resume/index.html') {
        try { body = fill(String(body), process.env[NAME]); } catch (error) { res.writeHead(500, { 'content-type': types['.txt'] }).end(error.message); return; }
      }
      res.writeHead(200, { 'content-type': types[extname(path)] ?? 'application/octet-stream' }).end(body);
    } catch {
      res.writeHead(404, { 'content-type': types['.html'] }).end(await readFile(join(root, '404.html')));
    }
  });
  return new Promise((done) => server.listen(port, '127.0.0.1', () => done(server)));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const server = await serve(Number(process.env.PORT) || 8080);
  console.log(`http://localhost:${server.address().port}`);
}
