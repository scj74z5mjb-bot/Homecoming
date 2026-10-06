import sys,re,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?s)<(script|style|noscript|svg).*?</\1>','',t)
t=re.sub(r'</(p|div|h\d|li|br)>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
