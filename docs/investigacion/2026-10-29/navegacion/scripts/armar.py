import json, html as H
import os; S=os.environ.get('PAGINA', os.path.dirname(os.path.abspath(__file__)))
inv=json.load(open(f'{S}/inv.json'))
head=open(f'{S}/armar_head.txt').read(); body=open(f'{S}/cuerpo.html').read(); tail=open(f'{S}/armar_tail.txt').read()
reh=[x for x in inv if x['cj']=='rehacer']; assert len(reh)==16, len(reh)
body=body.replace('__REHACER__',''.join(f"<li><b>{H.escape(x['t'])}</b> · {H.escape(x['donde'])} · {H.escape(x['v'])}</li>" for x in reh))
tail=tail.replace("const cj=x.cj==='sí'?'<span class=\"tag si\">Con cajitas</span>':x.cj==='no'?'<span class=\"tag no\">Sin cajitas</span>':'';",
  "const cj=x.cj==='sí'?'<span class=\"tag si\">Con cajitas</span>':x.cj==='rehacer'?'<span class=\"tag no\">Rehacer en cajitas</span>':'<span class=\"tag dest\" style=\"background:transparent;border:1px solid var(--raya);color:var(--suave)\">Sin cajitas: no lleva datos</span>';")
tail=tail.replace("(f==='sin'&&x.cj==='no'&&(x.dest==='pantalla completa'||x.dest==='hoja corta'))","(f==='sin'&&x.cj==='rehacer')")
tail=tail.replace("' de '+INV.length+' hojas'","' de '+INV.length+' versiones'")
assert "x.cj==='rehacer'" in tail and "f==='sin'&&x.cj==='rehacer'" in tail
head=head.replace(".inv{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px}",".inv{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;align-items:start}")
head=head.replace("ul.p{margin:0;padding-left:1.2em;display:grid;gap:6px;max-width:66ch}","ul.p,ol.p{margin:0;padding-left:1.2em;display:grid;gap:6px;max-width:66ch}")
out=head+body+tail.replace('__DATA__',json.dumps(inv,ensure_ascii=False))
open(f'{S}/hojas-y-pantallas.html','w').write(out); print(len(out))
