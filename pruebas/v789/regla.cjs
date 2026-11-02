// v789/regla.cjs · spec 6ac.2: qué cuenta como un emoji con dibujo (36 sí, 34 no). La escribió quien construyó (no es independiente); la regla vieja (5b14a8b9) falla 6. Uso: node pruebas/v789/regla.cjs [app/index.html]
const fs=require('fs');const H=fs.readFileSync(process.argv[2]||__dirname+'/../../app/index.html','utf8'),i=H.indexOf('let BG_EMO_RX'),j=H.indexOf('\n',H.indexOf('function bgEmoOk',i));
eval("var BG_EMO=['🏠'];"+H.slice(i,j).replace('let BG_EMO_RX','var BG_EMO_RX')+';globalThis.ok=bgEmoOk;');
const SI=['🇨🇷','🏴\u{E0067}\u{E0062}\u{E0073}\u{E0063}\u{E0074}\u{E007F}','1️⃣','#️⃣','👍🏽','👨‍👩‍👧‍👦','👨‍👩‍👧','☺️','©️','™️','🏳️‍🌈','🏳️‍⚧️','🏴‍☠️','❤️','✈️','🧑🏽‍❤️‍💋‍🧑🏻','👩‍🦰','🏃‍➡️','👁️‍🗨️','🐦‍🔥','🫎','🦜','🀄','🅰️','‼️','Ⓜ️','👍️🏽','🏠','🍚','❤️‍🔥','👨🏽‍👩🏽‍👧🏽‍👦🏽','🫱🏻‍🫲🏿','🧑‍🧑‍🧒','🏴','☝🏽','☝️'];
const NO=['☺','©','™','7',' ','🍚🍚','🇦','🏽','🍚🏽','🍚‍🍚‍🍚‍🍚‍🍚','❤','✈','🏠︎','‮🏠','🏠‮','🏠\u0000','🏠‍','<','<b>','a','12','🦜🦜','🏠'.repeat(9),'__proto__','🏠⃝','\u{E0067}','️','‍','🏠‍‍🐶','👍‍🏽','🏠a','',{},7];
let bad=[];SI.forEach(v=>{if(!ok(v))bad.push('debía aceptar '+v)});NO.forEach(v=>{if(ok(v))bad.push('debía rechazar '+JSON.stringify(v))});
console.log(JSON.stringify({si:SI.length,no:NO.length,mal:bad}));process.exit(bad.length?1:0);
