const $ = id => document.getElementById(id)
const fmt = n => n.toLocaleString('en-GB')
const money = n => n.toLocaleString('en-GB',{style:'currency', currency:'GBP'})
const months = [...new Set(data.map(r=>r.month))].sort()
const label = m => new Date(m+'-01T12:00:00').toLocaleDateString('en-GB',{month:'short', year:'numeric'})
const sum = (rows,k)=>rows.reduce((total,r)=>total+r[k],0)
const market=$('market'), statusFilter=$('status')
const markets=[...new Set(data.map(r=>r.country))].sort()
markets.forEach(c=>market.add(new Option(c,c)))
let series=[]
function row(name,value,pct,action){
 const box=document.createElement(action?'button':'div')
 box.className='rank'
 box.innerHTML='<div class="row"><span></span><b></b></div><i><em></em></i>'
 box.querySelector('span').textContent=name
 box.querySelector('b').textContent=value
 box.querySelector('em').style.width=pct+'%'
 if(action)box.onclick=action
 return box
}
function draw(){
 const base=data.filter(r=>(!statusFilter.value||r.status===statusFilter.value)&&(!$('complete').checked||r.month!=='2011-12'))
 const selected=base.filter(r=>!market.value||market.value===r.country)
 const gross=sum(selected,'amount')/1000,orders=sum(selected,'orders')
 const cards={'Gross sales':money(gross),'Sales invoices':fmt(orders),'Units sold':fmt(sum(selected,'units')),'Average invoice':orders?money(gross/orders):'—'}
 $('metrics').innerHTML=Object.entries(cards).map(([k,v])=>'<div class="metric">'+k+'<b>'+v+'</b></div>').join('')
 const ranks=markets.map(c=>[c,sum(base.filter(r=>r.country===c),'amount')]).filter(r=>r[1]>0).sort((a,b)=>b[1]-a[1])
 $('rank').replaceChildren()
 ranks.slice(0,6).forEach(([c,v])=>{
   const bar=row(c,money(v/1000),100*v/ranks[0][1],()=>{market.value=market.value===c?'':c;draw()})
   if(market.value===c)bar.classList.add('selected')
   $('rank').append(bar)
 })
 series=months.filter(m=>!$('complete').checked||m!=='2011-12').map(month=>{
   const rows=selected.filter(r=>r.month===month)
   return {month,amount:sum(rows,'amount')/1000,orders:sum(rows,'orders'),units:sum(rows,'units')}
 })
 const k=$('measure').value, show=n=>k==='amount'?money(n):fmt(n),max=Math.max(...series.map(r=>r[k]),1)
 const peak=series.filter(r=>r.month!=='2011-12').reduce((a,b)=>b[k]>a[k]?b:a)
 $('chart').replaceChildren()
 $('detail').textContent=orders?'':'No sales in this selection'
 series.forEach(r=>{
  const b=document.createElement('button'),partial=r.month==='2011-12'
  b.className='bar';b.dataset.partial=partial
  b.style.height=Math.max(1,100*r[k]/max)+'%'
  b.innerHTML='<span>'+label(r.month).slice(0,3)+'</span>'
  b.title=label(r.month)+' · '+show(r[k])+(partial?' · 9 days only':'')
  b.setAttribute('aria-label',b.title)
  b.onfocus=b.onclick=b.onmouseenter=()=>{
    $('chart').querySelectorAll('.active').forEach(e=>e.classList.remove('active'))
    b.classList.add('active');$('detail').textContent=b.title
  }
  $('chart').append(b)
  if(r===peak&&orders)b.onclick()
 })
 $('caveat').textContent=$('complete').checked?'Dec 2010 – Nov 2011 · Complete months only':'Striped bar: Dec 2011 includes only the first nine days.'
 $('story').textContent=orders?label(peak.month)+' led full months for '+$('measure').selectedOptions[0].text.toLowerCase()+' ('+show(peak[k])+'). '+(market.value||ranks[0][0])+' accounted for '+(100*(market.value?gross*1000:ranks[0][1])/sum(base,'amount')).toFixed(1)+'% of sales across markets for these filters.':'No matching sales. Try another market or clear the filters.'
}
function segments(){
 const k=$('segmentMetric').value,all=sum(rfm,k)
 $('segments').replaceChildren()
 ;[...rfm].sort((a,b)=>b[k]-a[k]).forEach(r=>{
   const share=100*r[k]/all
   $('segments').append(row(r.Segment,fmt(r.Customers)+' buyers · '+money(r.GrossGBP)+' · '+share.toFixed(1)+'%',share))
 })
}
function route(){
 const id=['customers','method'].includes(location.hash.slice(1))?location.hash.slice(1):'sales'
 document.querySelectorAll('section').forEach(s=>s.hidden=s.id!==id)
 document.querySelectorAll('nav a').forEach(a=>a.hash==='#'+id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))
 scrollTo(0,0)
}
$('download').onclick=()=>{
 const rows=series.map(r=>[r.month,market.value||'All',statusFilter.value||'All',r.amount.toFixed(3),r.orders,r.units,r.month==='2011-12'?'Partial':'Full'].join(','))
 const link=document.createElement('a')
 link.href=URL.createObjectURL(new Blob(['Month,Market,Status,GrossGBP,Invoices,Units,Coverage\n'+rows.join('\n')],{type:'text/csv'}))
 link.download='RetailLens-monthly.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1500)
}
for(const e of [market,statusFilter,$('measure'),$('complete')])e.onchange=draw
$('segmentMetric').onchange=segments
$('reset').onclick=()=>{market.value=statusFilter.value='';$('complete').checked=false;$('measure').value='amount';draw()}
window.addEventListener('hashchange',route)
draw();segments();route()

