#!/bin/bash
# uso: get.sh nombre url
curl -sS -L -m 40 -A "Mozilla/5.0" -o "$1.raw" -w "$1 %{http_code} %{size_download}\n" "$2"
python3 -I - "$1" <<'P'
import re,html,sys
n=sys.argv[1]
t=open(n+'.raw',encoding='utf8',errors='ignore').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>','\n',t); t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t)
t=re.sub(r'\n\s*\n+','\n',t)
open(n+'.txt','w').write(t)
P
