/* Las maquetas de cada opcion. Se incluyen dentro de plantilla.html (build.py).
   Reglas:
   - el marcado es el de la app v7.60 (capturar.py lo saca de la app de verdad); lo nuevo usa las clases del lenguaje aprobado (franja, cajitas, barras de 18 px);
   - los montos son los de loadDemo('base'); donde hace falta un monto que no existe (los grupos de lo basico, el colchon, lo gastado) se dice «de ejemplo»;
   - arte: solo el que ya existe en la app. Lo que no existe va en una caja punteada con su nombre (regla 8);
   - los textos nuevos que propone el informe salen de decisiones.json (T), asi un cambio del informe toca solo ese archivo;
   - lo que es anotacion de la pagina y no pantalla de la app lleva la clase «p-anno» (la prueba de textos no la cuenta). */
var V=DATA.val, F=DATA.frag, FT=DATA.frag_tight, VT=DATA.val_tight, PRO=DATA.pro, TIT=DATA.titulos;
var MINUS='−', CHEV='›', COL='₡';

function T(code,id,vars){
  var op=opOf(code),t=null;
  if(op&&op.textos){for(var i=0;i<op.textos.length;i++){if(op.textos[i].id===id){t=op.textos[i].es;break;}}}
  if(t===null)return '[falta el texto '+code+'/'+id+']';
  if(vars){Object.keys(vars).forEach(function(k){t=t.split('{'+k+'}').join(vars[k]);});}
  return esc(t);
}
function money(n){var s=String(Math.round(Math.abs(n))).replace(/\B(?=(\d{3})+(?!\d))/g,',');return COL+s;}
function art(k,cls){return '<img data-art="'+k+'" alt=""'+(cls?' class="'+cls+'"':'')+'>';}
function eb(t){return '<div class="eyebrow">'+t+'</div>';}
function bigN(t,cls){return '<div class="big'+(cls?' '+cls:'')+'">'+t+'</div>';}
function bodyP(t,cls){return '<p class="body'+(cls?' '+cls:'')+'">'+t+'</p>';}
function neg(m){return '<span class="nw">'+MINUS+m+'</span>';}
function rowB(lab,sub,amt,o){o=o||{};return '<button class="row-btn'+(o.ok?' ok':'')+'"><div class="name">'+lab+(sub?'<small>'+sub+'</small>':'')+'</div><div class="amt'+(o.cls?' '+o.cls:'')+'">'+amt+'</div>'+(o.nochev?'':'<span class="chev">'+CHEV+'</span>')+'</button>';}
function card(inner,cls,id){return '<section class="card'+(cls?' '+cls:'')+(id?' i-'+id:'')+'">'+inner+'</section>';}
function franja(artKey,inner,mod,id){return '<section class="card e3-hero e3-mesa'+(mod?' '+mod:'')+' i-'+(id||'moneyCard')+'"><span class="e3-art" aria-hidden="true">'+art(artKey)+'</span><div class="e3-body">'+inner+'</div></section>';}
function mini(lab,num,sub,tap){var tg=tap?'button':'section';return '<'+tg+' class="card mini"><span class="eyebrow">'+lab+'</span><span class="num">'+num+'</span><span class="sub">'+(sub||'')+'</span>'+(tap?'<span class="chev" aria-hidden="true">'+CHEV+'</span>':'')+'</'+tg+'>';}
function duo(items,cls){return '<div class="e1-duo'+(cls?' '+cls:'')+'">'+items.join('')+'</div>';}
function pdoor(label,cls,extra){return '<button class="door'+(cls?' '+cls:'')+'"><span class="dl">'+label+'</span>'+(extra||'')+'<span class="chev" aria-hidden="true">'+CHEV+'</span></button>';}
function sheet(inner,cls){return '<div class="sheet open sheet-m'+(cls?' '+cls:'')+'"><div class="sheet-handle"></div><div>'+inner+'</div></div>';}
function withSheet(main,sh){return '<div class="mk-dim">'+main+'</div>'+sheet(sh);}
function caja(nombre,alto){return '<div class="noart" style="min-height:'+(alto||80)+'px">'+esc(nombre)+'</div>';}
function anno(t){return '<p class="p-anno">'+esc(t)+'</p>';}
function bar18(pct,cls){return '<div class="bar thick'+(cls?' '+cls:'')+'"><i style="width:'+pct+'%"></i></div>';}
function q(frag,sel){var d=document.createElement('div');d.innerHTML=frag;var e=d.querySelector(sel);return e?e.innerHTML:'';}
function noHint(frag){return frag.replace(/<p class="hint"[^>]*>.*?<\/p>/,'');}
function fix(h){return h.replace(/@@(\w+)@@/g,function(m,k){return (ART[k]&&ART[k].day)||'';});}
function lrRound(vals){ /* porcentajes enteros que suman 100 (resto mayor) */
  var tot=vals.reduce(function(a,b){return a+b;},0),raw=vals.map(function(v){return v/tot*100;}),fl=raw.map(Math.floor);
  var rest=100-fl.reduce(function(a,b){return a+b;},0);
  raw.map(function(r,i){return {i:i,r:r-fl[i]};}).sort(function(a,b){return b.r-a.r||a.i-b.i;}).slice(0,rest).forEach(function(o){fl[o.i]++;});
  return fl;
}
function grupos(){var op=opOf('8b');return (op&&op.extra&&op.extra.grupos)||[];}
function tabsRow(items,on){return '<div class="p-chips" aria-hidden="true">'+items.map(function(t,i){return '<span'+(i===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function payOrder(o){
  o=o||{};
  var h=noHint(F.payOrder);
  if(o.pagadas)h=h.replace('Al mes, en total',o.pagadas);
  if(o.porPagar)h=h.replace('Una parte cada mes',o.porPagar);
  return h;
}
var M={};

/* ===== 1 · Lo que te queda ===== */
M['1a']=function(){
  return franja('wallet',eb('Lo que te queda')+bigN(V.left)+bodyP(q(F.moneyCard,'.i-mnWeek')));
};
M['1b']=function(){
  var main=franja('wallet',eb('Lo que te queda')+bigN(V.left))
    +duo([mini(T('1b','mini1'),'unos '+V.week,'',1),mini(T('1b','mini2'),V.daysToPay+' días','hasta el '+V.payday,1)]);
  var sh='<h3>'+T('1b','mini1')+'</h3>'+bodyP(T('1b','hoja'))
    +'<div class="p-sheetrow"><div class="name">Lo que te queda</div><div class="amt">'+V.left+'</div></div>'
    +'<div class="p-sheetrow"><div class="name">'+T('1b','mini1')+'</div><div class="amt">unos '+V.week+'</div></div>';
  return {h:withSheet(main,sh),max:900};
};
M['1c']=function(){
  return franja('wallet','<div class="p-top-row">'+eb('Lo que te queda')+'<span class="pill">'+T('1c','pastilla',{week:V.week})+'</span></div>'+bigN(V.left));
};

/* ===== 2 · Tu mes ===== */
M['2a']=function(){return payOrder();};
M['2b']=function(){
  return payOrder().replace('<div class="eyebrow">Tu mes</div>','<div class="eyebrow">Tu mes</div>'+duo([mini(T('2b','entra'),V.inc),mini(T('2b','sale'),V.salida)],'nest'));
};
M['2c']=function(){return payOrder({pagadas:T('2c','pagadas',{n:2,m:3}),porPagar:T('2c','porpagar')});};

/* ===== 3 · Los seis rotulos de Tu plata ===== */
function rotulos(cls){
  var hoy='<section class="focus-card"><div class="eyebrow">Tu próximo pago</div><div class="big">'+V.mp[0].amountTxt+'</div><p class="body">'+V.mp[0].name+'</p><button class="btn wide">Ya pagué</button></section>';
  var tip=q(F.moneyTip,'.body');
  var seis=card(eb('Lo que te queda')+bigN(V.left))
    +card(eb('Tu mes')+rowB('Te llega al mes','',V.inc)+rowB('Lo básico','',neg(V.ess)))
    +card(eb('Ahorro de emergencia')+bigN(V.fundBal))
    +card(eb('Un consejo')+bodyP(tip))
    +card(eb('Gastos del año')+'<h2 style="margin:0">'+q(F.yearlyCard,'h2')+'</h2>')
    +card(eb('Tu aguinaldo')+'<h2 style="margin:0">Tu aguinaldo</h2>');
  return '<div class="'+cls+'">'+hoy+seis+'</div>';
}
M['3a']=function(){return {h:rotulos(''),max:1400};};
M['3b']=function(){return {h:rotulos('lower'),max:1400};};

/* ===== 4 · Ahorro ===== */
function fundMarks(){var m=q(F.fundCard,'.fundmarks');return m?'<div class="fundmarks">'+m+'</div>':'';}
M['4a']=function(){return F.fundCard.replace('class="bar fundbar"','class="bar fundbar thick"');};
M['4b']=function(){
  var top='<span class="card-art">'+art('piggy')+'</span>'+eb('Ahorro de emergencia')+bigN(V.fundBal)+'<p class="money">'+q(F.fundCard,'.money')+'</p>'
    +'<div class="bar fundbar thick"><i style="width:75%"></i></div>'+fundMarks();
  return card(top)+duo([mini(T('4b','mini1'),V.months3,T('4b','mini1sub',{missing:V.missing}),1),mini(T('4b','mini2'),V.fundLogN,'',1)])
    +'<div class="btnrow"><button class="btn soft">Agregué</button><button class="btn soft">Usé</button></div>';
};
M['4c']=function(){
  var inner=eb('Ahorro de emergencia')+bigN(V.fundBal)+'<p class="money">'+q(F.fundCard,'.money')+'</p>'
    +'<div class="bar fundbar thick"><i style="width:75%"></i></div>'+fundMarks()
    +'<div class="runway"><span>Siguiente paso: tres meses</span><strong>'+V.months3+'</strong></div>'
    +'<p class="body" style="margin-top:12px">'+q(F.fundCard,'p.body')+'</p>'
    +'<div class="btnrow"><button class="btn soft">Agregué</button><button class="btn soft">Usé</button></div>'
    +'<button class="btn soft wide small fl-open">Entradas y salidas</button>';
  return {h:'<section class="card e3-hero e3-pig i-fundCard"><span class="e3-art" aria-hidden="true">'+art('piggy')+'</span><div class="e3-body">'+inner+'</div></section>',max:900};
};

/* ===== 5 · Ya pague ===== */
function cadena(anotarAlb){
  return '<div class="p-chain">'+anno('Hoja del gasto del año')+'<button class="btn wide alb-btn">Ya lo pagué</button>'
    +anno('Hoja de «Ya pagué»')+'<button class="btn wide'+(anotarAlb?' alb-btn':'')+'">Anotar el pago</button></div>';
}
M['5a']=function(){
  var h=F.sheetMes.replace(/<p class="hint">.*?<\/p>/,'<p class="hint">'+T('5a','recordatorio')+'</p>');
  return {h:'<div class="alb">'+sheet(h+cadena(false))+'</div>',max:1100};
};
M['5b']=function(){
  var h=F.sheetMes.replace(/<p class="hint">.*?<\/p>/,'<p class="hint">'+T('5b','recordatorio')+'</p>');
  return {h:'<div class="alb">'+sheet(h+cadena(true))+'</div>',max:1100};
};
M['5c']=function(){
  /* la primera es la que toca (seleccionada); la segunda sigue por pagar; la tercera se muestra ya anotada para que se vea «Pagado ✓» */
  var estados=[null,T('5c','porpagar'),'Pagado \u2713'];
  var rows=V.mp.map(function(m,i){
    var st=i===0?'toca pagar el '+m.due:estados[i];
    return '<div class="p-payrow'+(i===0?' on':'')+(i===2?' done':'')+'"><div class="name">'+esc(m.name)+'<span class="chev-in" aria-hidden="true"> \u203a</span><small>'+m.amountTxt+'</small></div><div class="st">'+st+'</div></div>';
  }).join('');
  var h='<span class="card-art">'+art('calendar')+'</span><h3>Pagos de este mes</h3><div class="p-payrows">'+rows+'</div>'
    +'<button class="btn wide alb-btn" style="margin-top:14px">Ya pagu\u00e9</button>';
  return {h:'<div class="alb">'+sheet(h)+'</div>',max:1100};
};
M['5d']=function(){
  return {h:sheet(F.sheetMes+'<div class="p-chain">'+anno('Hoja del gasto del año')+'<button class="btn soft wide">Ya lo pagué</button>'+anno('Hoja de «Ya pagué»')+'<button class="btn wide">Anotar el pago</button></div>'),max:1100};
};

/* ===== 6 · Cuando no alcanza ===== */
M['6a']=function(){return {h:FT.moneyCard+noHint(FT.payOrder),max:900};};
M['6b']=function(){
  var money0=FT.moneyCard.replace(/<p class="body i-mnShortTip">.*?<\/p>/,'');
  var ord=noHint(FT.payOrder).replace(/<\/section>\s*$/,pdoor(T('6b','puerta'))+'</section>');
  var sh='<h3>'+T('6b','puerta')+'</h3>'
    +'<div class="p-sheetrow"><div class="name">'+T('6b','f1')+'</div><span class="chev">'+CHEV+'</span></div>'
    +'<div class="p-sheetrow"><div class="name">'+T('6b','f2')+'</div><span class="chev">'+CHEV+'</span></div>'
    +'<div class="p-sheetrow"><div class="name">'+T('6b','f3')+'</div><span class="chev">'+CHEV+'</span></div>'
    +'<p class="hint">'+T('6b','cierre')+'</p>';
  return {h:withSheet(money0+ord,sh),max:1300};
};
M['6c']=function(){
  /* la cuenta se ve entera: faltan 43,000; el colchon cubre 30,000 (+); queda sin cubrir 13,000 */
  var colchon=30000, falta=-VT.leftN-colchon;
  var ord=noHint(FT.payOrder);
  ord=ord.replace(/(<div class="mn-tot)/,rowB(T('6c','imprevistos'),'','+'+money(colchon))+'$1')
         .replace('<span class="name">No alcanza por</span><span class="amt">'+VT.left.replace(/^\u20a1-/,COL)+'</span>','<span class="name">No alcanza por</span><span class="amt">'+money(falta)+'</span>');
  return {h:FT.moneyCard.replace(/<div class="big">[^<]*<\/div>/,'<div class="big">'+money(falta)+'</div>')+ord,max:1000};
};

/* ===== 7 · Gastos del año y aguinaldo ===== */
M['7a']=function(){return {h:F.yearlyCard+F.aguiCard,max:900};};
function hojaIngreso(extra){
  return '<h3>Te llega al mes</h3><div class="p-field"><label>Salario</label><div class="in">'+V.inc+'</div>'+extra+'</div>';
}
M['7b']=function(){
  return {h:withSheet(F.yearlyCard,hojaIngreso('<label>Monto del aguinaldo</label><div class="in">&nbsp;</div>')),max:900};
};
M['7c']=function(){
  return {h:withSheet(F.yearlyCard,hojaIngreso('<label>Monto del aguinaldo</label><div class="in">&nbsp;</div><label>'+T('7c','escolar')+'</label><div class="in">&nbsp;</div>')),max:900};
};

/* ===== 8 · Que es el PRO ===== */
var PAREJA={ana:425000,luis:600000};   /* por quincena y al mes: 850,000 + 600,000 = 1,450,000, el sueldo del ejemplo */
function pareja(){
  var total=PAREJA.ana*2+PAREJA.luis;
  return card('<div class="eyebrow">\u00bfQui\u00e9nes?</div><div class="seg" style="margin:0 0 10px"><button>Solo yo</button><button class="on">En pareja</button></div>')
    +card(eb('Lo que entra')+rowB('Salario','Ana \u00b7 por quincena',money(PAREJA.ana),{nochev:1})+rowB('Salario','Luis \u00b7 al mes',money(PAREJA.luis),{nochev:1})
      +'<div class="mn-tot" style="display:flex;border-top:2px solid var(--line);margin-top:4px;padding-top:12px;font-weight:700"><span class="name" style="flex:1">Entra</span><span class="amt">'+money(total)+'</span></div>');
}
function card6meses(n){
  /* la tabla del borrador (6 meses), con sus montos: diciembre y enero salen distintos */
  var txt=PRO['6 meses'],filas=[];
  ['nov','dic','ene','feb','mar','abr'].slice(0,n||3).forEach(function(m){
    var r=new RegExp(m+'\\s+(\\S+)\\s+(\\S+)\\s+(\\S+)').exec(txt);
    if(r)filas.push('<tr><td>'+m+'</td><td class="r">'+r[1]+'</td><td class="r">'+r[2]+'</td><td class="r">'+r[3]+'</td></tr>');
  });
  return card(eb('6 meses')+'<table class="lines p-6m"><tr><th>Mes</th><th class="r">Entra</th><th class="r">Queda</th><th class="r">Sobre del a\u00f1o</th></tr>'+filas.join('')+'</table>');
}
M['8a']=function(){
  return {h:tabsRow(['Armar','El mes','6 meses'],0)+pareja()
    +card(eb('Lo b\u00e1sico')+rowB('Lo b\u00e1sico (lo que anotaste en Homecoming)','Mitad y mitad',money(V.essN),{nochev:1}))
    +card6meses(3),max:1400};
};
function filasGrupos(){
  var g=grupos(),tot=g.reduce(function(a,x){return a+x.monto;},0);
  return g.map(function(x){return rowB(esc(x.es),x.sub?esc(x.sub):'',money(x.monto));}).join('')
    +'<div class="mn-tot" style="display:flex;border-top:2px solid var(--line);margin-top:4px;padding-top:12px;font-weight:700"><span class="name" style="flex:1">Lo básico</span><span class="amt">'+money(tot)+'</span></div>';
}
M['8b']=function(){
  return {h:tabsRow(['Armar','El mes','6 meses'],0)+pareja()+card(eb('Lo básico')+filasGrupos()),max:1000};
};
M['8c']=function(){
  var g=grupos().slice(0,5),gasto=(opOf('8c').extra||{}).gastado||[];
  var rows=g.map(function(x,i){var gs=gasto[i]||0,p=Math.min(100,Math.round(gs/x.monto*100));
    return '<div class="p-barrow"><div class="t"><span class="name">'+esc(x.es)+'</span><span class="amt">'+money(gs)+'</span></div><small>'+T('8c','planeado',{monto:money(x.monto)})+'</small>'+bar18(p)+'</div>';}).join('');
  return {h:tabsRow(['Armar','El mes','6 meses'],1)+card(eb(T('8c','titulo'))+rows),max:900};
};
M['8d']=function(){
  var coach=(/TE SUGIERO \| ([^|]*)\|/.exec(PRO['El mes'])||[0,''])[1].trim();
  return {h:tabsRow(['Armar','El mes','Quincenas','6 meses'],0)+pareja()+cardQuincena(true)+card6meses(3)
    +'<section class="card p-coachcard"><div class="eyebrow">Te sugiero</div><p class="body">'+esc(coach)+'</p></section>'
    +'<button class="btn wide">Descargar para Excel</button>',max:1900};
};

/* ===== 9 · Quincena ===== */
/* El mismo ejemplo para 9a y 9b: dos pagos (800,000 y 650,000: suman el sueldo del ejemplo); lo basico y los gastos del
   año, mitad y mitad; cada deuda en la quincena de su dia; el ahorro en la segunda. La segunda quincena no alcanza. */
function mitades(){
  var p1=800000, p2=V.incN-p1, ess=V.essN/2, yr=V.yrN/2, deb1=0, deb2=0;
  V.debts.forEach(function(d){var m=V.mp.filter(function(x){return x.id===d.id;})[0];var amt=m?m.amount:d.min;if(d.due<=15)deb1+=amt;else deb2+=amt;});
  var s1=ess+deb1+yr, s2=ess+deb2+yr+V.fundMoN;
  return {p1:p1,p2:p2,ess:ess,yr:yr,deb1:deb1,deb2:deb2,s1:s1,s2:s2,q1:p1-s1,q2:p2-s2};
}
M['9a']=function(){
  var m=mitades();
  function total(qq){return '<div class="tot"><span>'+(qq<0?'No alcanza por':'Lo que te queda')+'</span><span>'+money(qq)+'</span></div>';}
  function bloque(t,pago,deb,fund,qq){
    return '<div class="p-split"><div class="hd">'+t+'</div>'
      +rowB(T('9a','llega'),'',money(pago),{nochev:1})
      +rowB('Lo b\u00e1sico','',neg(money(m.ess)))
      +rowB('Tus deudas','',neg(money(deb)))
      +(fund?rowB('Apart\u00e1 tu ahorro de emergencia','',neg(money(V.fundMoN))):'')
      +rowB('Gastos del a\u00f1o','',neg(money(m.yr)))
      +total(qq)+'</div>';
  }
  var hoja=hojaIngreso('<div class="p-sheetrow" style="padding:10px 0"><div class="name">'+T('9a','toggle')+'</div><span class="pill">'+T('9a','si')+'</span></div>');
  var tu='<section class="card i-payOrder">'+eb('Tu mes')+bloque(T('9a','q1'),m.p1,m.deb1,false,m.q1)+bloque(T('9a','q2'),m.p2,m.deb2,true,m.q2)+'</section>';
  return {h:withSheet(tu,hoja),max:1300};
};
function cardQuincena(conAviso){
  var m=mitades();
  function bloque(t,e,s,qq,aviso){
    return '<div class="p-split"><div class="hd">'+t+'</div>'+rowB('Entra','',money(e),{nochev:1})+rowB('Sale','',neg(money(s)),{nochev:1})
      +'<div class="tot"><span>Queda</span><span>'+(qq<0?MINUS:'')+money(qq)+'</span></div>'+(aviso?'<p class="body" style="margin-top:8px">'+aviso+'</p>':'')+'</div>';
  }
  return card(eb('Por quincena')+bloque('Del 1 al 15',m.p1,m.s1,m.q1)+bloque('Del 16 al fin de mes',m.p2,m.s2,m.q2,conAviso&&m.q2<0?T('9b','aviso',{amount:money(-m.q2)}):''));
}
M['9b']=function(){
  return {h:tabsRow(['Armar','El mes','Quincenas','6 meses'],2)+cardQuincena(true),max:1100};
};
M['9c']=function(){
  return {h:'<div style="opacity:.55">'+payOrder()+'</div>'+caja('Sin cambios: la quincena espera a la beta',70),max:900};
};

/* ===== 10 · El mes del PRO ===== */
function listaMes(conBarras){
  var g=grupos(),inc=V.incN,filas=[];
  filas.push({n:T('10a','entra'),m:V.incN,pos:true});
  g.forEach(function(x){filas.push({n:esc(x.es),m:x.monto});});
  filas.push({n:'Deudas',m:V.debtN});
  filas.push({n:'Ahorro',m:V.fundMoN});
  filas.push({n:T('10a','apartado'),m:V.yrN});
  var h='';
  filas.forEach(function(f){
    if(conBarras&&!f.pos){
      var p=f.m/inc*100;
      h+='<div class="p-barrow"><div class="t"><span class="name">'+f.n+'</span><span class="amt">'+neg(money(f.m))+'</span><span class="pc">'+(p<1?'<1':Math.round(p))+' %</span></div>'+bar18(Math.max(1,p).toFixed(1))+'</div>';
    }else{
      h+=rowB(f.n,'',f.pos?money(f.m):neg(money(f.m)));
    }
  });
  h+='<div class="mn-tot" style="display:flex;border-top:2px solid var(--line);margin-top:4px;padding-top:12px;font-weight:700"><span class="name" style="flex:1">'+T('10a','queda')+'</span><span class="amt">'+V.left+'</span></div>';
  return h;
}
function cabezaMes(){return '<div class="eyebrow">El mes</div><div class="big" style="margin-top:0">'+V.left+'</div><p class="money" style="margin-bottom:6px">'+T('10a','queda')+'</p>';}
M['10a']=function(){return {h:tabsRow(['Armar','El mes','6 meses'],1)+card(cabezaMes()+listaMes(false)),max:1100};};
M['10b']=function(){return {h:tabsRow(['Armar','El mes','6 meses'],1)+card(cabezaMes()+listaMes(true)),max:1200};};
function ringSVG(parts,centro){
  /* la misma geometria que el anillo de «Debés en total» de la app (shTotal): radio 64, trazo 22, separacion 2, etiquetas afuera */
  var R=64,C=2*Math.PI*R,GAP=2,tot=parts.reduce(function(a,x){return a+x.v;},0),pct=lrRound(parts.map(function(x){return x.v;}));
  var fr=parts.map(function(x){return Math.max(x.v/tot,.015);}),fs=fr.reduce(function(a,b){return a+b;},0),acc=0,arcos='',etiquetas='';
  parts.forEach(function(x,k){
    var f=fr[k]/fs,len=Math.max(1,f*C-GAP),off=-acc*C,mid=(acc+f/2)*2*Math.PI;acc+=f;
    var sn=Math.sin(mid),cs=Math.cos(mid),anc=sn>.35?'start':sn<-.35?'end':'middle',lr=anc==='middle'?86:81;
    arcos+='<circle cx="125" cy="95" r="'+R+'" fill="none" stroke="var(--ring-'+(k+1)+')" stroke-width="22" stroke-dasharray="'+len.toFixed(2)+' '+(C-len).toFixed(2)+'" stroke-dashoffset="'+off.toFixed(2)+'" transform="rotate(-90 125 95)"/>';
    if(x.v/tot>=.08)etiquetas+='<text x="'+(125+lr*sn).toFixed(1)+'" y="'+(95-lr*cs+4).toFixed(1)+'" text-anchor="'+anc+'" class="ring-pct">'+pct[k]+'%</text>';
  });
  var fsz=V.inc.length>9?14:16;
  return {svg:'<svg class="ring" viewBox="0 0 250 190" style="overflow:visible" aria-hidden="true">'+arcos+etiquetas+'<text x="125" y="93" text-anchor="middle" class="ring-tot" style="font-size:'+fsz+'px">'+V.inc+'</text><text x="125" y="110" text-anchor="middle" class="ring-sub">'+centro+'</text></svg>',pct:pct};
}
M['10c']=function(){
  var g=grupos(),casa=0,comida=0,tot=g.reduce(function(a,x){return a+x.monto;},0);
  g.forEach(function(x){if(x.clave==='casa')casa+=x.monto;else if(x.clave==='comida')comida+=x.monto;});
  var nombre=function(k){return esc(g.filter(function(x){return x.clave===k;})[0].es);};
  var parts=[{n:'Deudas',v:V.debtN},{n:nombre('casa'),v:casa},{n:nombre('comida'),v:comida},{n:T('10c','resto'),v:tot-casa-comida},{n:T('10c','ahorros'),v:V.fundMoN+V.yrN},{n:T('10a','queda'),v:V.leftN}];
  var r=ringSVG(parts,T('10c','centro'));
  var legend=parts.map(function(x,i){return '<button class="row-btn"><span class="ring-dot" style="background:var(--ring-'+(i+1)+')"></span><div class="name">'+x.n+'<small>'+r.pct[i]+' %</small></div><div class="amt">'+money(x.v)+'</div></button>';}).join('');
  var main=tabsRow(['Armar','El mes','6 meses'],1)+card(cabezaMes()+listaMes(false)+pdoor(T('10c','puerta')));
  var sh='<h3>'+T('10c','puerta')+'</h3><div class="p-donut">'+r.svg+'</div><div class="p-legend">'+legend+'</div>';
  return {h:withSheet(main,sh),max:2200};
};

/* ===== 11 · Como se ofrece el PRO ===== */
M['11a']=function(){
  return card(eb('Ajustes')+rowB('Datos de ejemplo','','')+rowB(T('11a','fila'),'',''));
};
M['11b']=function(){
  var ess=F.sheetEss.replace('<div class="btnrow">',pdoor(T('11b','puerta'))+'<div class="btnrow">');
  var oferta=card('<h3 style="font:700 1.5rem/1.2 var(--serif);letter-spacing:-.03em">'+T('11b','titulo')+'</h3><div class="p-3l"><p>'+T('11b','l1')+'</p><p>'+T('11b','l2')+'</p><p>'+T('11b','l3')+'</p></div>'+caja('precio en colones, en grande (por definir)',64)
    +'<div class="p-pair" style="margin-top:14px"><button class="btn">'+T('11b','ver')+'</button><button class="btn">'+T('11b','ahora')+'</button></div>');
  return {h:sheet(ess)+'<div class="mk" style="padding-bottom:0">'+anno('Al tocar la fila abre:')+'</div>'+oferta,max:1300};
};
M['11c']=function(){
  var ord=noHint(F.payOrder).replace(/<\/section>\s*$/,pdoor(T('11c','puerta'),'pro','<span class="pill">'+T('11c','pill')+'</span>')+'</section>');
  return {h:ord,max:900};
};

/* ===== 12 · Progreso arriba de los pagos ===== */
M['12a']={tab:'progress',h:function(){return F.jarHero;}};
M['12b']={tab:'progress',h:function(){
  var frase=T('12b','frase',{n:V.jarLeft,name:V.jarNext});
  var h=F.jarHero.replace(/<p class="body" style="margin-top:10px">.*?<\/p>/s,'<p class="body" style="margin-top:10px">'+frase+'</p>');
  return h.replace(/<button class="door".*?<\/button>/s,'<div class="p-wayrow"><div class="top"><span>Cuánto del camino llevás</span><span class="val">'+V.pct+'%</span><span class="chev">'+CHEV+'</span></div>'+bar18(V.pct)+'</div>');
}};
M['12c']={tab:'progress',h:function(){
  var parts=F.jarHero.replace(/<p class="body" style="margin-top:10px">.*?<\/p>/s,'').replace(/<button class="door".*?<\/button>/s,'');
  return parts+duo([mini(T('12c','mini1'),T('12c','mini1num',{n:V.jarLeft}),V.jarNext,1),mini('Cuánto del camino llevás',V.pct+'%',bar18(V.pct),1)],'prog-duo');
}};

/* ===== 13 · Cajitas de los stickers ===== */
M['13a']={tab:'progress',h:function(){return fix(F.stkCard);}};
function stkEdit(fn){var d=document.createElement('div');d.innerHTML=fix(F.stkCard);fn(d);return d.innerHTML;}
M['13b']={tab:'progress',h:function(){
  return stkEdit(function(d){
    var fs=d.querySelectorAll('figure');
    /* el que sigue por ahorro dice cuanto falta; el que es la misma marca del tarrito no lleva linea: el tarrito ya dice cuantas horas faltan */
    fs[1].querySelector('figcaption span').innerHTML=T('13b','fund',{amount:V.missing});
    fs[2].querySelector('figcaption span').remove();
  });
}};
M['13c']={tab:'progress',h:function(){
  return stkEdit(function(d){
    var fs=d.querySelectorAll('figure');
    fs[1].querySelector('figcaption span').remove();
    fs[2].querySelector('figcaption span').remove();
    var v=d.querySelector('.door .val');if(v)v.remove();
    d.querySelectorAll('.slot-wm,.slot-no').forEach(function(e){e.remove();});
  });
}};

/* ===== 14 · Historial de pagos ===== */
var UNDO='Deshacer el último pago';
function stkMini(){
  var m=/<svg viewBox="0 0 160 110" class="stk-fr".*?<\/svg>/s.exec(fix(F.stickerDeuda));
  return m?'<span class="stk-mini" title="'+esc(TIT.stickerDeuda)+'">'+m[0]+'</span>':'';
}
M['14a']={tab:'progress',h:function(){return F.paysCard;}};
M['14b']={tab:'progress',h:function(){
  var h=F.paysCard.replace(/<button class="btn soft small"[^>]*>Deshacer el último pago<\/button>/,'');
  h=h.replace('<button class="row-btn" data-action="dhist" data-id="d2" data-p="p4">','<button class="row-btn p-hasstk" data-action="dhist" data-id="d2" data-p="p4">'+stkMini());
  return h.replace(/<\/section>\s*$/,pdoor(UNDO)+'</section>');
}};
M['14c']={tab:'progress',h:function(){
  return F.paysCard.replace(/<button class="btn soft small"[^>]*>Deshacer el último pago<\/button>/,'');
}};

/* ===== 15 · «¿Como funciona esta pantalla?» ===== */
function tuPlataCuerpo(){return franja('wallet',eb('Lo que te queda')+bigN(V.left)+bodyP(q(F.moneyCard,'.i-mnWeek')));}
M['15a']=function(){
  return {h:'<h1>'+esc(TIT.plata)+'</h1><p class="lead">'+esc(TIT.plataLead)+'</p>'+tuPlataCuerpo()+'<div class="p-gap" aria-hidden="true">· · ·</div>'+F.tourEnd,max:1000};
};
M['15b']=function(){
  return {h:'<h1>'+esc(TIT.plata)+'</h1><p class="lead">'+esc(TIT.plataLead)+'</p>'+F.tourTop+tuPlataCuerpo()+'<div class="p-gap" aria-hidden="true">· · ·</div>',max:1000};
};
M['15c']=function(){
  return {h:anno('La primera vez, hasta que el recorrido se vea:')+'<h1>'+esc(TIT.plata)+'</h1>'+F.tourTop+'<div class="p-gap" aria-hidden="true">· · ·</div>'
    +anno('Después, al final:')+F.tourEnd,max:700};
};

function MOCK(code){
  var m=M[code];
  if(!m){var op=opOf(code);return {tab:'savings',max:0,h:caja('Falta dibujar '+code+(op&&op.dibuja?': '+op.dibuja:''),120)};}
  var r=typeof m==='function'?m():m;
  if(typeof r==='string')return {tab:'savings',h:fix(r),max:0};
  var out={tab:r.tab||'savings',max:r.max||0};
  out.h=fix(typeof r.h==='function'?r.h():r.h);
  return out;
}
