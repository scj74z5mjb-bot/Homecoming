import re, sys, os, json
from html.parser import HTMLParser
p="finerd-y-homecoming.html"
raw=open(p,encoding="utf-8").read()
size=os.path.getsize(p)
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.imgs=[]; s.words_all=[]; s.words_nocap=[]; s.tags=set(); s.skip=0; s.cap=0; s.errs=[]
        s.void={"img","br","meta","link","hr","input"}
        s.in_script=False
    def handle_starttag(s,tag,attrs):
        s.tags.add(tag)
        a=dict(attrs)
        if tag=="img": s.imgs.append((a.get("src",""),a.get("alt")))
        if tag in ("script","style","title"): s.skip+=1
        if tag=="figcaption": s.cap+=1
        if tag not in s.void: s.stack.append(tag)
    def handle_endtag(s,tag):
        if tag in ("script","style","title"): s.skip-=1
        if tag=="figcaption": s.cap-=1
        if tag in s.void: return
        if not s.stack or s.stack[-1]!=tag: s.errs.append(("cierre",tag,s.stack[-3:]))
        else: s.stack.pop()
    def handle_data(s,d):
        if s.skip: return
        w=re.findall(r"\S+",d)
        s.words_all+=w
        if not s.cap: s.words_nocap+=w
P_=P(); P_.feed(raw); P_.close()
text=re.sub(r"data:image/[^\"']+","",raw)
res={}
res["tamano_MB"]=round(size/1024/1024,2)
res["imagenes"]=len(P_.imgs)
res["img_todas_data"]=all(s.startswith("data:image") for s,_ in P_.imgs)
res["img_con_alt"]=all(a for _,a in P_.imgs)
res["palabras_sin_pies"]=len(P_.words_nocap)
res["palabras_total"]=len(P_.words_all)
res["etiquetas_sin_cerrar"]=P_.stack
res["errores_cierre"]=P_.errs
res["figcaptions"]=len(re.findall(r"<figcaption",raw))
res["preguntas"]=len(re.findall(r'class="q"',raw))
for bad in ["<!doctype","<html","<head","<body"]:
    res["tiene_"+bad]=bool(re.search(re.escape(bad)+r"[\s>]",raw.lower()))
low=text.lower()
res["7 oct"]="7 oct" in low
for w in ["claude","opus","sonnet","haiku","gpt","gemini","fable","llama","mistral","copilot"]:
    if w in low: res["modelo_"+w]=True
tuteo=[w for w in ["tú ","puedes","tienes","quieres","haces","sabes","necesitas","debes","eres ","mira ","dime","dices","piensas","mírate"," tu mismo"] if w in low]
res["tuteo"]=tuteo
res["tokens_root"]=all(f"--{t}:" in raw.split("</style>")[0].split("@media")[0] for t in ["bg","fg","muted","accent","card","line"])
css=raw.split("<style>")[1].split("</style>")[0]
res["bloque_oscuro_media"]=bool(re.search(r'@media \(prefers-color-scheme: dark\)\{\s*:root:not\(\[data-theme="light"\]\)',css))
res["bloque_data_theme_dark"]=':root[data-theme="dark"]' in css
res["color_dark_scheme"]=css.count("color-scheme:dark")
# colores literales fuera de los bloques de tokens
rest=re.sub(r":root\{[^}]*\}","",css)
rest=re.sub(r"@media \(prefers-color-scheme: dark\)\{.*?\n\}\n","",rest,flags=re.S)
rest=re.sub(r":root:not\(\[data-theme=\"light\"\]\)\{[^}]*\}","",rest)
rest=re.sub(r":root\[data-theme=\"dark\"\]\{[^}]*\}","",rest)
res["colores_literales_fuera_de_tokens"]=re.findall(r"#[0-9A-Fa-f]{3,8}\b|rgba?\([^)]*\)",rest)
res["recursos_externos"]=sorted(set(re.findall(r'(?:href|src)="(https?://[^"]+)"',text)))
res["title"]=re.findall(r"<title>(.*?)</title>",raw)
res["title_dentro_8KB"]=raw.find("<title>")<8192
res["alert_confirm_prompt"]=bool(re.search(r"\b(alert|confirm|prompt)\(",raw)) or "window.print" in raw or "mailto:" in raw or "<iframe" in raw
print(json.dumps(res,ensure_ascii=False,indent=1))
