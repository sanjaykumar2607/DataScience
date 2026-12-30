import { cpSync, existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

process.chdir(dirname(fileURLToPath(import.meta.url)));
const output = '_site';
for (const file of ['index.html', 'portfolio.css']) {
  cpSync(file, join(output, file));
}
for (const project of ['CityPulse', 'RetailLens']) {
  cpSync(join(project, 'docs'), join(output, project), { recursive: true });
}
for (const file of readdirSync(output, {recursive: true})) {
  if (!file.endsWith('.html')) continue;
  const html = readFileSync(join(output, file), 'utf8');
  for (const [, value] of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    if (/^(?:[a-z]+:|#)/i.test(value)) continue;
    let path = resolve(output, dirname(file), value.split(/[?#]/)[0]);
    if (existsSync(path) && statSync(path).isDirectory()) path = join(path, 'index.html');
    if (!existsSync(path)) throw new Error(file + ' missing ' + value);
  }
  console.log('Checked', file);
}
