// Fills resume/index.html with the link from NEXT_PUBLIC_RESUME_URL, so the link is never in the repo.
// The deploy workflow runs `node scripts/resume.js _site`. The preview server uses fill() directly.
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const NAME = 'NEXT_PUBLIC_RESUME_URL';

export function fill(html, link = '') {
  let url;
  try { url = new URL(link.trim()); } catch { /* reported below */ }
  if (url?.protocol !== 'https:') throw new Error(`${NAME} must be a full https:// link. Add it on GitHub under Settings > Secrets and variables > Actions > Variables.`);
  const safe = url.href.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/'/g, '%27').replace(/</g, '&lt;');
  return html.replaceAll('%RESUME_URL%', () => safe);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const file = join(process.argv[2], 'resume/index.html');
  try {
    writeFileSync(file, fill(readFileSync(file, 'utf8'), process.env[NAME]));
    console.log(`Resume link added to ${file}`);
  } catch (error) {
    console.error(`::error title=Resume link::${error.message}`);
    process.exit(1);
  }
}
