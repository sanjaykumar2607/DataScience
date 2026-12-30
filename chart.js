const $ = selector => document.querySelector(selector);
const data = JSON.parse($('#monthly').textContent);
const slider = $('#chart input');
const plot = $('#chart svg');
const controls = [...document.querySelectorAll('.switch button')];
const dates = data.map((_,i)=>new Date(2010,11+i,1));
const month = (i,style='long') => dates[i].toLocaleDateString('en-GB',{month:style, year:'numeric'});
let metric = 0;
function draw(){
  const values = data.map(row=>row[metric]);
  const max = metric?3000:1600000;
  const axis = metric?['0','750','1.5k','2.25k','3k']:['£0','£400k','£800k','£1.2m','£1.6m'];
  const x = i => 51 + 414*i/11;
  const y = v => 163 - 147*v/max;
  const points=values.map((v,i)=>x(i)+','+y(v)).join(' ');
  plot.innerHTML = `<defs><linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
    <stop stop-color="#0eb18a" stop-opacity=".36"/><stop offset="1" stop-color="#13b28b" stop-opacity=".02"/></linearGradient></defs>
    ${axis.map((label,i)=>`<text x="42" y="${y(max*i/4)+4}" text-anchor="end">${label}</text><path d="M51 ${y(max*i/4)}H465" stroke="#dce7e5" stroke-dasharray="3 4"/>`).join('')}
    <polygon points="51,163 ${points} 465,163" fill="url(#fill)"/>
    <polyline points="${points}" fill="none" stroke="#00866e" stroke-linejoin="round" stroke-width="3.5"/>
    ${values.map((v,i)=>`<circle cx="${x(i)}" cy="${y(v)}" r="3.6" fill="white" stroke="#00866e" stroke-width="2"/>`).join('')}
    ${[0,2,4,6,8,11].map((i,j)=>`<text x="${x(i)}" y="188" text-anchor="${i===11?'end':'middle'}">${["Dec ’10","Feb","Apr","Jun","Aug","Nov ’11"][j]}</text>`).join('')}
    <g id="marker"><line stroke="#00866e" stroke-dasharray="4 3"/><circle r="12" fill="#00a486" opacity=".15"/><circle r="5.5" fill="#00866e" stroke="white" stroke-width="2"/></g>`;
  function show(){
    const i=Number(slider.value),v=values[i];
    const diff=i?(v/values[i-1]-1)*100:0;
    const label=(metric?'Orders':'Gross sales')+' · '+month(i);
    const number=(metric?'':'£')+Math.round(v).toLocaleString('en-GB');
    $('#period').textContent=label;
    $('#number').textContent=number;
    $('#growth').hidden=i===0;
    $('#growth').classList.toggle('negative', diff<0);
    $('#growth').textContent=(diff<0?'↓ ':'↑ ')+Math.abs(diff).toFixed(1)+'%';
    $('#marker').setAttribute('transform',`translate(${x(i)},${y(v)})`);
    $('#marker line').setAttribute('y2',163-y(v));
    slider.setAttribute('aria-valuetext',label+' '+number+(i?', '+diff.toFixed(1)+'% vs previous month':''));
  }
  slider.oninput=show;
  show();
}
controls.forEach((button,i)=>button.onclick=()=>{
  controls.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  metric=i;
  draw();
});
slider.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse'||e.buttons)return;
  const bounds=slider.getBoundingClientRect();
  slider.value=Math.round((e.clientX-bounds.left)*11/bounds.width);
  slider.oninput();
});
draw();
function menu(open){
  $('#toggle').setAttribute('aria-expanded',String(open));
  $('#toggle').textContent=open?'×':'☰';
  $('#menu').classList.toggle('open',open);
}
$('#toggle').onclick=()=>menu(!$('#menu').classList.contains('open'));
document.addEventListener('click',e=>{if(!e.target.closest('#toggle'))menu(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('#menu').classList.contains('open')){menu(false);$('#toggle').focus()}});
