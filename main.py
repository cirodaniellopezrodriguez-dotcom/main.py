<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FLET</title><meta name="theme-color" content="#0f172a">
<style>
body{font-family:Arial;background:#0f172a;color:white;padding:16px;margin:0}
.card{background:#1e293b;border-radius:16px;padding:16px;margin-bottom:12px}
input{width:100%;padding:12px;margin:6px 0;border-radius:10px;border:0;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;border:0;border-radius:12px;background:#22c55e;color:white;font-size:17px;font-weight:bold;margin-top:6px}
.green{color:#22c55e}.yellow{color:#eab308}.red{color:#ef4444}
.row{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #334155;gap:6px;align-items:center}
.small{color:#94a3b8;font-size:13px}
label{font-size:13px;color:#94a3b8}
.box{background:#0f172a;border-radius:10px;padding:10px;margin-top:8px}
.chip{padding:10px 12px;border-radius:10px;background:#334155;margin:4px 4px 4px 0;display:inline-block;font-size:14px}
.chip.on{background:#22c55e;color:white;font-weight:bold}
.badge{font-size:11px;padding:4px 8px;border-radius:20px}
.est{background:#422006;color:#fbbf24}.comp{background:#14532d;color:#4ade80}
.btnMini{width:auto;padding:6px 10px;font-size:12px;border-radius:8px}
</style></head><body>
<h2>FLET - SIN INTERNET</h2>
<div class="card" style="background:#312e81">
<b>🔄 RESPALDO AUTOMATICO</b><br>
<span class="small">Conectalo UNA vez y cada cambio se guarda solo en el mismo archivo. No se borra al liberar espacio.</span>
<button style="background:#a855f7" onclick="conectarRespaldo()">CONECTAR RESPALDO AUTOMATICO</button>
<div id="estadoRespaldo" class="small" style="text-align:center;margin-top:8px">Respaldo NO conectado</div>
<button style="background:#334155" onclick="importarRespaldo()">IMPORTAR RESPALDO SI SE BORRO TODO</button>
<input type="file" id="fileInput" accept=".json" style="display:none" onchange="leerArchivo(event)">
</div>
<div class="card" style="background:#312e81">
<b>💰 MIS GANANCIAS GENERALES</b><br><br>
<label>De fecha</label><input id="repDesde" type="date" oninput="calcReporte()">
<label>A fecha</label><input id="repHasta" type="date" oninput="calcReporte()">
<div class="box" style="text-align:center"><div class="small">GANASTE EN ESE PERIODO</div><h2 id="ganPeriodo" class="green" style="margin:4px">$0</h2><div class="small" id="detPeriodo"></div></div>
<div class="box" style="text-align:center"><div class="small">EN ESTE ANO 2026 HAS GANADO</div><h2 id="ganAnio" class="green" style="margin:4px">$0</h2><div class="small" id="detAnio"></div></div>
</div>
<div class="card"><b>ELIGE CHAMBA:</b><br><div id="listaChambas"></div><button style="background:#a855f7" onclick="nuevaChamba()">+ AGREGAR OTRA CHAMBA</button></div>
<div class="card">
Cliente / Trabajo:<input id="cliente" placeholder="Ej: Don Juan - Pintar cuarto" oninput="saveCalc()" inputmode="text" autocomplete="off">
<label>Fecha cotizacion</label><input id="fCot" type="date" oninput="saveCalc()">
Cotizacion total $<input id="cot" type="number" inputmode="numeric" pattern="[0-9]*" placeholder="50000" oninput="saveCalc()">
<label>MI % DE GANANCIA</label><input id="pct" type="number" inputmode="numeric" pattern="[0-9]*" value="30" oninput="saveCalc()">
<div class="box">Mi ganancia si termino: <b id="ganTotal" class="green">$0</b><br>Presupuesto para gastar: <b id="presGastar" style="color:#38bdf8">$0</b><br>Estado: <b id="estadoChamba"></b> <button class="btnMini" style="background:#22c55e" onclick="toggleTerminar()">Cambiar a Terminada / En curso</button></div>
<label>Fecha anticipo</label><input id="fAnt" type="date" oninput="saveCalc()">
Anticipo $<input id="ant" type="number" inputmode="numeric" pattern="[0-9]*" placeholder="50000" oninput="saveCalc()">
<div class="small">Total cobrado: <b id="totAb" style="color:white">$0</b> | Te deben: <b id="deben" style="color:#fbbf24">$0</b></div>
<div class="box">Tu ganancia apartada: <b id="ganApartada" class="green">$0</b><br>Para gastar: <b id="paraGastar" style="color:#38bdf8">$0</b></div>
</div>
<div class="card"><b>ABONOS</b><br><br><label>Fecha abono</label><input id="abFecha" type="date"><input id="abDesc" placeholder="Ej: Abono 1" inputmode="text" autocomplete="off"><input id="abMonto" type="number" inputmode="numeric" pattern="[0-9]*" placeholder="Monto $"><button style="background:#f59e0b" onclick="addAbono()">+ Agregar abono</button><div id="listaAb"></div></div>
<div class="card"><b>LISTA DE MATERIAL / GASTOS</b><br><span class="small">ESTIMADO = para cotizar, no te lo descuenta. COMPRADO = ya lo compraste, ya te lo descuenta.</span><br><br><label>Fecha</label><input id="gFecha" type="date"><input id="desc" placeholder="Ej: Pintura" inputmode="text" autocomplete="off"><input id="monto" type="number" inputmode="numeric" pattern="[0-9]*" placeholder="Monto estimado $"><button style="background:#38bdf8" onclick="addGasto()">+ Agregar a la lista (Estimado)</button><div class="box">Total estimado: <b id="totEst">$0</b> | Ya comprado: <b id="totComp" class="red">$0</b> | Falta por comprar: <b id="totFalta" class="yellow">$0</b></div><div id="lista"></div></div>
<div class="card" style="text-align:center"><div class="small">DINERO PARA GASTAR QUE TE QUEDA</div><h1 id="enMano" style="margin:5px">$0</h1><div id="alerta" style="font-weight:bold;padding:10px;border-radius:10px"></div><div class="small" id="detalleCaja"></div><hr style="border-color:#334155"><div class="small">GANANCIA REAL SI TERMINAS HOY (Cotizacion - Lo comprado)</div><h1 id="gan" class="green" style="margin:5px">$0</h1><h2 id="porc">0% de ganancia real</h2><div class="small" id="resumen"></div></div>
<button style="background:#ef4444" onclick="borrarChamba()">BORRAR ESTA CHAMBA</button>
<script>
const KEY='trabajosV1';
let chambas = JSON.parse(localStorage.getItem(KEY) || '[]');
if(chambas.length==0){ chambas=[nuevaObj('Chamba 1')]; }
let idx=0;
let fileHandle=null;
function nuevaObj(nombre){ return {nombre, cliente:'', cot:0, pct:30, fCot:'', fAnt:'', ant:0, gastos:[], abonos:[], terminada:false, fechaFin:''}; }
function hoy(){ return new Date().toISOString().slice(0,10); }
function cur(){ return chambas[idx]; }
async function conectarRespaldo(){
  try{
    if(!window.showSaveFilePicker){
      alert('Tu Chrome no deja conectar automatico. Te activo el modo auto-descarga: cada que guardes, se baja solo el respaldo. Dale Reemplazar cuando te pregunte.');
      fileHandle='auto-download';
      document.getElementById('estadoRespaldo').innerText='Respaldo automatico por descarga activado - Dale Reemplazar cuando te pregunte';
      return;
    }
    fileHandle = await window.showSaveFilePicker({suggestedName:'respaldo-flet.json', types:[{description:'Respaldo FLET', accept:{'application/json':['.json']}}]});
    await escribirRespaldo();
    document.getElementById('estadoRespaldo').innerText='Respaldo automatico CONECTADO - Se actualiza solo en el mismo archivo';
    alert('Listo wey. Ya quedo conectado. De aqui en adelante se actualiza solo.');
  }catch(e){ alert('No se conecto. Intenta de nuevo.'); }
}
async function escribirRespaldo(){
  if(!fileHandle) return;
  const datos = JSON.stringify(chambas);
  try{
    if(fileHandle==='auto-download'){
      const blob=new Blob([datos],{type:'application/json'});
      const a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='respaldo-flet.json'; a.click();
      return;
    }
    const writable = await fileHandle.createWritable();
    await writable.write(datos);
    await writable.close();
    document.getElementById('estadoRespaldo').innerText='Respaldo actualizado solo: '+new Date().toLocaleTimeString();
  }catch(e){}
}
function importarRespaldo(){ document.getElementById('fileInput').click(); }
function leerArchivo(e){
  const f=e.target.files[0]; if(!f) return;
  const r=new FileReader();
  r.onload=()=>{ try{ chambas=JSON.parse(r.result); idx=0; save(); loadCurrent(); alert('Listo, se recuperaron tus chambas'); }catch(err){ alert('Ese archivo no es valido'); } };
  r.readAsText(f);
}
function save(){ localStorage.setItem(KEY, JSON.stringify(chambas)); escribirRespaldo(); }
function renderChambas(){
 document.getElementById('listaChambas').innerHTML = chambas.map((c,i)=>{
   let comp=c.gastos.filter(g=>g.comprado).reduce((s,g)=>s+g.m,0);
   let ta=c.ant+c.abonos.reduce((s,g)=>s+g.m,0);
   let para=ta - ta*(c.pct/100); let queda=para-comp;
   let color = queda<0 ? 'ROJO' : para>0 && queda<=para*0.2 ? 'AMARILLO' : 'VERDE';
   return `<span class="chip ${i==idx?'on':''}" onclick="cambiar(${i})">${color} ${c.cliente||c.nombre} ${c.terminada?'OK':''} - $${queda.toLocaleString()} para gastar</span>`;
 }).join('');
}
function cambiar(i){ saveCurrent(); idx=i; loadCurrent(); }
function saveCurrent(){
 let c=cur(); if(!c) return;
 c.cliente=document.getElementById('cliente').value; c.cot=+document.getElementById('cot').value||0; c.pct=+document.getElementById('pct').value||30; c.fCot=document.getElementById('fCot').value; c.fAnt=document.getElementById('fAnt').value; c.ant=+document.getElementById('ant').value||0; save();
}
function loadCurrent(){
 let c=cur();
 document.getElementById('cliente').value=c.cliente; document.getElementById('cot').value=c.cot||''; document.getElementById('pct').value=c.pct; document.getElementById('fCot').value=c.fCot; document.getElementById('fAnt').value=c.fAnt; document.getElementById('ant').value=c.ant||'';
 render(); renderAb(); calc();
}
function saveCalc(){ saveCurrent(); calc(); }
function nuevaChamba(){
 saveCurrent();
 let n=prompt('Nombre de la nueva chamba:', 'Chamba '+(chambas.length+1));
 if(!n) return;
 chambas.push(nuevaObj(n)); idx=chambas.length-1; save(); loadCurrent();
}
function borrarChamba(){
 if(!confirm('Borrar esta chamba? '+cur().cliente)) return;
 chambas.splice(idx,1); if(chambas.length==0) chambas=[nuevaObj('Chamba 1')]; idx=0; save(); loadCurrent();
}
function toggleTerminar(){
 let c=cur(); c.terminada=!c.terminada;
 if(c.terminada) c.fechaFin = hoy();
 else c.fechaFin='';
 save(); calc(); renderChambas();
}
function calcReporte(){
 let desde=document.getElementById('repDesde').value; let hasta=document.getElementById('repHasta').value;
 let anio=new Date().getFullYear();
 let totPeriodo=0, cntP=0, totAnio=0, cntA=0;
 chambas.forEach(c=>{
   if(!c.terminada) return;
   let f=c.fechaFin||c.fCot; if(!f) return;
   let gan=(c.cot||0) - c.gastos.filter(g=>g.comprado).reduce((s,g)=>s+g.m,0);
   let anioF=parseInt(f.slice(0,4));
   if(anioF==anio){ totAnio+=gan; cntA++; }
   if(desde && hasta && f>=desde && f<=hasta){ totPeriodo+=gan; cntP++; }
 });
 if(desde && hasta){
   document.getElementById('ganPeriodo').innerText='$'+totPeriodo.toLocaleString();
   document.getElementById('detPeriodo').innerText=cntP+' chambas terminadas del '+desde+' al '+hasta;
 } else {
   document.getElementById('ganPeriodo').innerText='Elige fechas arriba';
   document.getElementById('detPeriodo').innerText='';
 }
 document.getElementById('ganAnio').innerText='$'+totAnio.toLocaleString();
 document.getElementById('detAnio').innerText=cntA+' chambas terminadas en '+anio;
}
function calc(){
 let c=cur(); let cot=c.cot; let a=c.ant; let p=c.pct/100;
 let est=c.gastos.reduce((s,g)=>s+g.m,0);
 let comp=c.gastos.filter(g=>g.comprado).reduce((s,g)=>s+g.m,0);
 let falta=est-comp;
 let ta=a+c.abonos.reduce((s,g)=>s+g.m,0);
 let ganTotal=cot*p; let presGastar=cot-ganTotal;
 let ganApartada=ta*p; let paraGastar=ta-ganApartada;
 let ganReal=cot-comp; let porcReal=cot>0?Math.round(ganReal/cot*100):0;
 let enMano=paraGastar-comp;
 document.getElementById('totEst').innerText='$'+est.toLocaleString();
 document.getElementById('totComp').innerText='$'+comp.toLocaleString();
 document.getElementById('totFalta').innerText='$'+falta.toLocaleString();
 document.getElementById('estadoChamba').innerText=c.terminada?'TERMINADA el '+c.fechaFin:'EN CURSO';
 document.getElementById('ganTotal').innerText='$'+ganTotal.toLocaleString();
 document.getElementById('presGastar').innerText='$'+presGastar.toLocaleString();
 document.getElementById('totAb').innerText='$'+ta.toLocaleString();
 document.getElementById('deben').innerText='$'+(cot-ta).toLocaleString();
 document.getElementById('ganApartada').innerText='$'+ganApartada.toLocaleString();
 document.getElementById('paraGastar').innerText='$'+paraGastar.toLocaleString();
 document.getElementById('gan').innerText='$'+ganReal.toLocaleString();
 document.getElementById('porc').innerText=porcReal+'% de ganancia real';
 document.getElementById('resumen').innerText='Cotizado $'+cot.toLocaleString()+' - Ya comprado $'+comp.toLocaleString()+' = Si terminas hoy ganas $'+ganReal.toLocaleString();
 let el=document.getElementById('enMano'); let al=document.getElementById('alerta');
 el.innerText='$'+enMano.toLocaleString();
 document.getElementById('detalleCaja').innerText='Para gastar tienes $'+paraGastar.toLocaleString()+' - Ya compraste $'+comp.toLocaleString()+' = Te queda $'+enMano.toLocaleString()+'. Te falta por comprar $'+falta.toLocaleString()+'. Tu ganancia apartada $'+ganApartada.toLocaleString()+' NO se toca.';
 if(enMano<0){ el.style.color='#ef4444'; al.innerText='YA TE ACABASTE LO PARA GASTAR - PIDE ABONO YA'; al.style.background='#450a0a'; }
 else if(paraGastar>0 && enMano <= paraGastar*0.2){ el.style.color='#eab308'; al.innerText='TE QUEDA POCO PARA GASTAR - YA PIDE ABONO'; al.style.background='#422006'; }
 else { el.style.color='#22c55e'; al.innerText='TIENES LANA PARA SEGUIR JALANDO'; al.style.background='#14532d'; }
 renderChambas(); save(); calcReporte();
}
function addAbono(){
 let f=document.getElementById('abFecha').value||hoy();
 let d=document.getElementById('abDesc').value||'Abono'; let m=+document.getElementById('abMonto').value;
 if(!m) return alert('Pon cuanto te abonaron');
 cur().abonos.push({d,m,f}); document.getElementById('abDesc').value=''; document.getElementById('abMonto').value=''; document.getElementById('abFecha').value=hoy();
 renderAb(); calc();
}
function addGasto(){
 let f=document.getElementById('gFecha').value||hoy();
 let d=document.getElementById('desc').value; let m=+document.getElementById('monto').value;
 if(!d||!m) return alert('Pon que gastaste y cuanto');
 cur().gastos.push({d,m,f,comprado:false}); document.getElementById('desc').value=''; document.getElementById('monto').value=''; document.getElementById('gFecha').value=hoy();
 render(); calc();
}
function toggleComprado(i){
 let g=cur().gastos[i];
 if(!g.comprado){
   let real=prompt('Cuanto te costo en realidad '+g.d+'? (estimado $'+g.m+')', g.m);
   if(real!==null && +real) g.m=+real;
 }
 g.comprado=!g.comprado; render(); calc();
}
function editGasto(i){
 let g=cur().gastos[i];
 let nuevo=prompt('Nuevo monto para '+g.d+' (antes $'+g.m+'):', g.m);
 if(nuevo===null) return;
 let nm=+nuevo; if(!nm) return alert('Pon un numero valido');
 let nd=prompt('Nuevo nombre:', g.d);
 if(nd) g.d=nd; g.m=nm;
 render(); calc();
}
function render(){
 document.getElementById('lista').innerHTML=cur().gastos.map((g,i)=>`<div class="row"><span>${g.f} - ${g.d} <span class="badge ${g.comprado?'comp':'est'}">${g.comprado?'COMPRADO':'ESTIMADO'}</span></span><span><b>$${g.m.toLocaleString()}</b><br><button class="btnMini" style="background:${g.comprado?'#334155':'#22c55e'}" onclick="toggleComprado(${i})">${g.comprado?'Regresar a estimado':'Ya lo compre'}</button> <span onclick="editGasto(${i})" style="color:#38bdf8">Editar</span> <span onclick="cur().gastos.splice(${i},1);render();calc()" style="color:red"> X</span></span></div>`).join('');
}
function renderAb(){
 document.getElementById('listaAb').innerHTML=cur().abonos.map((g,i)=>`<div class="row"><span>${g.f} - ${g.d}</span><b>$${g.m.toLocaleString()} <span onclick="cur().abonos.splice(${i},1);renderAb();calc()" style="color:red"> X</span></b></div>`).join('');
}
document.getElementById('abFecha').value=hoy(); document.getElementById('gFecha').value=hoy();
document.getElementById('repDesde').value=new Date().getFullYear()+'-01-01'; document.getElementById('repHasta').value=hoy();
loadCurrent();
</script></body></html>
