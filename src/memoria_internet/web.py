"""Trilingual page for ARA 1398 (EN default, PT, ES). Magenta hyperlink graph."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1398 — Internet Memory Explorer</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#701a75,transparent),radial-gradient(820px 520px at 112% 112%,#4a044e,transparent),#160512;color:#fdf4ff}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(240,171,252,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fae8ff;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#e879f9,#a21caf);color:#fff}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#f0abfc;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(240,171,252,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.node{cursor:pointer}.node circle{fill:#d946ef;stroke:#fff;stroke-width:2}.node text{fill:#fae8ff;font:600 12px system-ui}
.node.sel circle{fill:#facc15}.node.orphan circle{fill:#701a75}
.edge{stroke:#e879f9;stroke-width:1.8;opacity:.65}.edge.bridge{stroke:#facc15;stroke-width:3.4;opacity:.95}
.edge.onpath{stroke:#fff;stroke-width:4;opacity:1}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(240,171,252,.25);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:28px;display:block;overflow-wrap:anywhere}.kpi span{color:#f0abfc;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent;overflow-wrap:anywhere}
.row.sel{border-color:#e879f9}.fact{padding:11px 14px;border-radius:15px;background:rgba(217,70,239,.14);margin-top:9px;line-height:1.5;overflow-wrap:anywhere}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(240,171,252,.35);background:#1d0718;color:#fdf4ff;padding:14px;font-family:monospace}
select{flex:1 1 140px;min-width:0;border-radius:999px;padding:11px 14px;border:1px solid rgba(240,171,252,.4);background:#2a0a24;color:#fdf4ff;font-weight:700}
.flex{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:12px}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#e879f9,#a21caf);color:#fff;cursor:pointer}
.btn.ghost{background:rgba(255,255,255,.1);color:#fae8ff}
.note{color:#e9d5ff;font-size:14px;line-height:1.55;margin-top:16px;overflow-wrap:anywhere}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1398 · 127.0.0.1:13980</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="graph"></h2>
<svg id="graph" viewBox="0 0 640 520" style="width:100%;height:auto" role="img"></svg>
<p class="note" data-i18n="graphhint"></p>
<div id="selected" class="fact"></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="nodes"></span><b id="k-nodes">–</b></div>
<div class="kpi"><span data-i18n="links"></span><b id="k-links">–</b></div>
<div class="kpi"><span data-i18n="components"></span><b id="k-comps">–</b></div>
<div class="kpi"><span data-i18n="density"></span><b id="k-density">–</b></div>
</div>
<h2 data-i18n="hubs"></h2><div id="hubs"></div>
<h2 data-i18n="curiosities"></h2><div id="facts"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="pathfinder"></h2>
<div class="flex"><label data-i18n="from"></label><select id="from"></select>
<label data-i18n="to"></label><select id="to"></select>
<button class="btn" id="findpath" data-i18n="findpath"></button></div>
<p class="note" id="pathresult"></p></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="explore"></h2>
<p class="note" data-i18n="explorehint"></p>
<textarea id="input" spellcheck="false"></textarea>
<div class="flex"><button class="btn" id="analyze" data-i18n="analyze"></button>
<button class="btn ghost" id="loaddemo" data-i18n="loadDemo"></button></div>
<p class="note" id="error"></p><p class="note" data-i18n="limits"></p></section>
</div>
<script>
const I18N={
en:{title:"Internet Memory Explorer",subtitle:"Follow the hyperlinks of the old web: hubs, orphan pages, bridge links and shortest paths — from local metadata only. No URL is ever fetched.",graph:"Hyperlink graph",graphhint:"Bigger nodes have more hyperlinks. Yellow edges are bridges: remove one and a corner of this web falls off. Click a node to inspect it.",indicators:"Indicators",nodes:"Nodes",links:"Hyperlinks",components:"Components",density:"Density",hubs:"Hubs (most connected)",curiosities:"Curiosities",pathfinder:"Shortest path (breadth-first search)",from:"From",to:"To",findpath:"Find path",pathresult:"Shortest directed path",nopath:"No directed path between these nodes.",undirected:"No directed path; ignoring direction, the route is",explore:"Explore your own metadata",explorehint:"Paste JSON with nodes (id, title, url, year, kind) and links ([source, target] pairs). Addresses are labels only — nothing is downloaded.",analyze:"Explore metadata",loadDemo:"Reload demo",orphans:"Orphans",sinks:"Dead ends",bridges:"Bridges",degree:"degree",indeg:"in",outdeg:"out",selected:"Selected node",limits:"Honest limits: this reads only the metadata you provide, so it cannot discover pages you did not list. Bridge search is skipped above 800 hyperlinks.",error:"Could not explore that JSON",hubFact:"The great hub is {id}, with degree {degree}: the crossroads of this little web.",orphanFact:"{count} orphan page(s) with no hyperlinks at all: {ids}.",bridgeFact:"{count} bridge hyperlink(s) hold this web together: {edges}.",spanFact:"Memory spans {oldest} ({oldest_year}) to {newest} ({newest_year}).",sinkFact:"{count} dead end(s) link nowhere onward: {ids}.",diameterFact:"The farthest corners are {value} clicks apart (graph diameter).",year:"year",kind:"kind"},
pt:{title:"Explorador de Memória da Internet",subtitle:"Siga os hiperlinks da web antiga: hubs, páginas órfãs, links-ponte e caminhos mais curtos — só a partir de metadados locais. Nenhuma URL é buscada.",graph:"Grafo de hiperlinks",graphhint:"Nós maiores têm mais hiperlinks. Arestas amarelas são pontes: remova uma e um canto desta web se desprende. Clique num nó para inspecionar.",indicators:"Indicadores",nodes:"Nós",links:"Hiperlinks",components:"Componentes",density:"Densidade",hubs:"Hubs (mais conectados)",curiosities:"Curiosidades",pathfinder:"Caminho mais curto (busca em largura)",from:"De",to:"Para",findpath:"Achar caminho",pathresult:"Caminho dirigido mais curto",nopath:"Sem caminho dirigido entre estes nós.",undirected:"Sem caminho dirigido; ignorando a direção, a rota é",explore:"Explore seus próprios metadados",explorehint:"Cole JSON com nodes (id, title, url, year, kind) e links (pares [origem, destino]). Endereços são só rótulos — nada é baixado.",analyze:"Explorar metadados",loadDemo:"Recarregar demo",orphans:"Órfãos",sinks:"Becos sem saída",bridges:"Pontes",degree:"grau",indeg:"entrada",outdeg:"saída",selected:"Nó selecionado",limits:"Limites honestos: isto lê só os metadados que você fornece, então não descobre páginas que você não listou. A busca de pontes é pulada acima de 800 hiperlinks.",error:"Não foi possível explorar esse JSON",hubFact:"O grande hub é {id}, com grau {degree}: a encruzilhada desta webzinha.",orphanFact:"{count} página(s) órfã(s) sem hiperlink algum: {ids}.",bridgeFact:"{count} hiperlink(s)-ponte seguram esta web: {edges}.",spanFact:"A memória vai de {oldest} ({oldest_year}) a {newest} ({newest_year}).",sinkFact:"{count} beco(s) sem saída não levam adiante: {ids}.",diameterFact:"Os cantos mais distantes estão a {value} cliques (diâmetro do grafo).",year:"ano",kind:"tipo"},
es:{title:"Explorador de la Memoria de Internet",subtitle:"Sigue los hipervínculos de la web antigua: centros, páginas huérfanas, enlaces puente y caminos más cortos — solo desde metadatos locales. Nunca se busca una URL.",graph:"Grafo de hipervínculos",graphhint:"Los nodos más grandes tienen más hipervínculos. Las aristas amarillas son puentes: quita una y un rincón de esta web se desprende. Haz clic en un nodo para inspeccionarlo.",indicators:"Indicadores",nodes:"Nodos",links:"Hipervínculos",components:"Componentes",density:"Densidad",hubs:"Centros (más conectados)",curiosities:"Curiosidades",pathfinder:"Camino más corto (búsqueda en anchura)",from:"Desde",to:"Hasta",findpath:"Buscar camino",pathresult:"Camino dirigido más corto",nopath:"Sin camino dirigido entre estos nodos.",undirected:"Sin camino dirigido; ignorando la dirección, la ruta es",explore:"Explora tus propios metadatos",explorehint:"Pega JSON con nodes (id, title, url, year, kind) y links (pares [origen, destino]). Las direcciones son solo etiquetas: no se descarga nada.",analyze:"Explorar metadatos",loadDemo:"Recargar demo",orphans:"Huérfanas",sinks:"Callejones sin salida",bridges:"Puentes",degree:"grado",indeg:"entrada",outdeg:"salida",selected:"Nodo seleccionado",limits:"Límites honestos: esto lee solo los metadatos que entregas, así que no descubre páginas que no listaste. La búsqueda de puentes se omite sobre 800 hipervínculos.",error:"No se pudo explorar ese JSON",hubFact:"El gran centro es {id}, con grado {degree}: la encrucijada de esta pequeña web.",orphanFact:"{count} página(s) huérfana(s) sin ningún hipervínculo: {ids}.",bridgeFact:"{count} hipervínculo(s) puente sostienen esta web: {edges}.",spanFact:"La memoria va de {oldest} ({oldest_year}) a {newest} ({newest_year}).",sinkFact:"{count} callejón(es) sin salida no llevan más lejos: {ids}.",diameterFact:"Los rincones más lejanos están a {value} clics (diámetro del grafo).",year:"año",kind:"tipo"}
};
let lang=localStorage.getItem("ara1398-lang")||"en";
if(!I18N[lang])lang="en";
let summary=null,current=null,selectedId=null;
const t=k=>I18N[lang][k]||k;
const fill=(s,o)=>s.replace(/\\{(\\w+)\\}/g,(m,k)=>o[k]!==undefined?o[k]:m);
function applyLang(){
  document.documentElement.lang=lang==="pt"?"pt-BR":lang;
  document.querySelectorAll("[data-i18n]").forEach(el=>el.textContent=t(el.dataset.i18n));
  document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
  if(summary)render();
}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{
  lang=b.dataset.lang;localStorage.setItem("ara1398-lang",lang);applyLang();
});
function facts(s){
  const out=[];
  if(s.hubs.length)out.push(fill(t("hubFact"),s.hubs[0]));
  if(s.orphans.length)out.push(fill(t("orphanFact"),{count:s.orphans.length,ids:s.orphans.join(", ")}));
  if(s.bridges.length)out.push(fill(t("bridgeFact"),{count:s.bridges.length,edges:s.bridges.map(e=>e.join("–")).join(", ")}));
  if(s.oldest&&s.newest)out.push(fill(t("spanFact"),{oldest:s.oldest.id,oldest_year:s.oldest.year,newest:s.newest.id,newest_year:s.newest.year}));
  if(s.sinks.length)out.push(fill(t("sinkFact"),{count:s.sinks.length,ids:s.sinks.join(", ")}));
  if(s.diameter)out.push(fill(t("diameterFact"),{value:s.diameter}));
  return out;
}
function render(){
  const s=summary;if(!s)return;
  document.getElementById("k-nodes").textContent=s.node_count;
  document.getElementById("k-links").textContent=s.edge_count;
  document.getElementById("k-comps").textContent=s.component_count;
  document.getElementById("k-density").textContent=s.density;
  const pos={},cx=320,cy=260,R=195;
  s.nodes.forEach((n,i)=>{const a=-Math.PI/2+2*Math.PI*i/Math.max(s.nodes.length,1);
    pos[n.id]=[cx+R*Math.cos(a),cy+R*Math.sin(a)];});
  const bridgeSet=new Set(s.bridges.map(e=>e.slice().sort().join("|")));
  const path=s.path&&s.path.length?s.path:(s.undirected_path||[]);
  const pathSet=new Set();for(let i=0;i+1<path.length;i++){pathSet.add(path[i]+"|"+path[i+1]);pathSet.add(path[i+1]+"|"+path[i]);}
  let svg="";
  s.links.forEach(e=>{const a=pos[e[0]],b=pos[e[1]];
    const cls=pathSet.has(e[0]+"|"+e[1])?"edge onpath":(bridgeSet.has(e.slice().sort().join("|"))?"edge bridge":"edge");
    svg+='<line class="'+cls+'" x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'"/>';});
  s.nodes.forEach(n=>{const p=pos[n.id],r=13+3*n.degree;
    svg+='<g class="node'+(n.id===selectedId?" sel":"")+(n.degree===0?" orphan":"")+'" data-id="'+n.id+'">'
      +'<circle cx="'+p[0]+'" cy="'+p[1]+'" r="'+r+'"/>'
      +'<text x="'+p[0]+'" y="'+(p[1]+r+16)+'" text-anchor="middle">'+n.id+" ("+n.degree+")</text></g>";});
  document.getElementById("graph").innerHTML=svg;
  document.querySelectorAll(".node").forEach(g=>g.onclick=()=>{selectedId=g.dataset.id;render();});
  const sel=s.nodes.find(n=>n.id===selectedId)||s.nodes[0];
  if(sel)document.getElementById("selected").textContent=t("selected")+": "+sel.title+" · "+sel.url
    +" · "+t("year")+" "+(sel.year||"–")+" · "+t("kind")+" "+sel.kind
    +" · "+t("degree")+" "+sel.degree+" ("+t("indeg")+" "+sel.in_degree+" / "+t("outdeg")+" "+sel.out_degree+")";
  document.getElementById("hubs").innerHTML=s.hubs.map(h=>
    '<div class="row'+(h.id===selectedId?" sel":"")+'" data-hub="'+h.id+'"><strong>'+h.id+"</strong><span>"
    +t("degree")+" "+h.degree+" · "+t("indeg")+" "+h.in_degree+" · "+t("outdeg")+" "+h.out_degree+"</span></div>").join("");
  document.querySelectorAll("[data-hub]").forEach(r=>r.onclick=()=>{selectedId=r.dataset.hub;render();});
  document.getElementById("facts").innerHTML=facts(s).map(f=>'<div class="fact">'+f+"</div>").join("");
  const opts=s.nodes.map(n=>'<option value="'+n.id+'">'+n.id+"</option>").join("");
  const fromEl=document.getElementById("from"),toEl=document.getElementById("to");
  const fv=fromEl.value,tv=toEl.value;
  fromEl.innerHTML=opts;toEl.innerHTML=opts;
  fromEl.value=s.path_from||fv||s.nodes[0].id;
  toEl.value=s.path_to||tv||s.nodes[s.nodes.length-1].id;
  const pr=document.getElementById("pathresult");
  if(s.path&&s.path.length)pr.textContent=t("pathresult")+": "+s.path.join(" → ")+" ("+(s.path.length-1)+")";
  else if(s.undirected_path&&s.undirected_path.length)pr.textContent=t("undirected")+": "+s.undirected_path.join(" — ");
  else if(s.path_from)pr.textContent=t("nopath");
}
async function post(data){
  const r=await fetch("/api/explore",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
  const j=await r.json();if(!r.ok)throw new Error(j.error||r.status);return j;
}
async function loadDemo(){
  const r=await fetch("/api/demo");summary=await r.json();
  current={nodes:summary.nodes.map(n=>({id:n.id,title:n.title,url:n.url,year:n.year,kind:n.kind})),
           links:summary.links,from:summary.path_from,to:summary.path_to};
  document.getElementById("input").value=JSON.stringify(current,null,2);
  selectedId=summary.hubs.length?summary.hubs[0].id:null;
  document.getElementById("error").textContent="";render();
}
document.getElementById("loaddemo").onclick=loadDemo;
document.getElementById("analyze").onclick=async()=>{
  try{current=JSON.parse(document.getElementById("input").value);
    summary=await post(current);selectedId=summary.hubs.length?summary.hubs[0].id:null;
    document.getElementById("error").textContent="";render();}
  catch(e){document.getElementById("error").textContent=t("error")+": "+e.message;}
};
document.getElementById("findpath").onclick=async()=>{
  try{const data=Object.assign({},current,{from:document.getElementById("from").value,to:document.getElementById("to").value});
    summary=await post(data);render();}
  catch(e){document.getElementById("error").textContent=t("error")+": "+e.message;}
};
applyLang();loadDemo();
</script></body></html>
"""
