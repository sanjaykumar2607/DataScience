import { cpSync, existsSync, readFileSync, readdirSync, statSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

process.chdir(dirname(fileURLToPath(import.meta.url)));
const output = '_site';
const read = file => readFileSync(file, 'utf8');
mkdirSync(output, {recursive:true});
for (const file of ['portfolio.css','chart.js','assets']) {
  cpSync(file, join(output, file), {recursive:true});
}
// These two existing sites keep their original public paths and files.
for (const project of ['CityPulse', 'RetailLens']) {
  cpSync(join(project, 'docs'), join(output, project), { recursive: true });
}

const esc = s => s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
function url(s) {
  if (s.startsWith('https://') && new URL(s).hostname) return esc(s);
  if (/^\.\/[\w./-]+$/.test(s) && !s.includes('..')) return esc(s);
  throw Error('Expected HTTPS or a local ./ path: '+s);
}
const projects = JSON.parse(read('projects.json'));
const cards = projects.map(p => {
  for (const field of ['title','category','summary','finding','live']) {
    if (typeof p[field]!=='string'||!p[field].trim()) throw Error('Missing '+field+' in projects.json');
  }
  const name = esc(p.title);
  return `<article class="card">
    ${p.image?`<a class="preview" href="${url(p.live)}" aria-label="Open ${name}"><img src="${url(p.image)}" alt="${name} dashboard preview" loading="lazy"></a>`:''}
    <div class="copy"><div class="category">${esc(p.category)}</div>
    <h3>${name}</h3>
    <strong>${esc(p.summary)}</strong>
    <p>${esc(p.finding)}</p>
    <div class="tags">${(p.tools||[]).map(t=>'<span>'+esc(t)+'</span>').join('')}</div>
    <div class="actions"><a class="button" href="${url(p.live)}">${esc(p.label||'Open dashboard')} ↗</a>
    ${p.source?`<a href="${url(p.source)}">Source code ↗</a>`:''}</div></div>
  </article>`;
}).join('\n');

// Read the public aggregate only. December 2011 ends on the 9th.
const rows = JSON.parse(read('RetailLens/docs/data.js').match(/const data=(\[.*?\]);/s)[1]);
const months = Array.from({length:12},(_,i)=>{
  const month = new Date(Date.UTC(2010,11+i,1)).toISOString().slice(0,7);
  const r = rows.filter(x=>x.month===month);
  if(!r.length) throw Error('No records for '+month);
  return [r.reduce((n,x)=>n+x.amount,0)/1000,r.reduce((n,x)=>n+x.orders,0)];
});
if (rows.reduce((n,x)=>n+x.orders,0)!==19960 || rows.reduce((n,x)=>n+x.amount,0)!==10666684544) throw Error('RetailLens totals changed');
const html = read('index.html').replace('<!-- projects -->',()=>cards).replace('<!-- monthly -->',JSON.stringify(months));
writeFileSync(join(output,'index.html'),html);
for (const file of readdirSync(output, {recursive: true})) {
  if (!file.endsWith('.html')) continue;
  const html = read(join(output, file));
  for (const [, value] of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    if (/^(?:[a-z]+:|#)/i.test(value)) continue;
    let path = resolve(output, dirname(file), value.split(/[?#]/)[0]);
    if (existsSync(path) && statSync(path).isDirectory()) path = join(path, 'index.html');
    if (!path.startsWith(resolve(output)+sep) || !existsSync(path)) throw new Error(file + ' missing ' + value);
  }
  console.log('Checked', file);
}
