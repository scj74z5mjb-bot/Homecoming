import sys,re
modo,ent,sal=sys.argv[1:4]; s=open(ent,encoding='utf-8').read()
if modo=='salfuera':  # la salpicada fuera del espejo (queda del lado contrario)
    i=s.index('<div class="bz-espejo">'); j=s.index('<div class="bz-salpica',i)
    # cierre del espejo: justo antes del labio
    k=s.index('<img class="bz-labio"',i)
    assert s[k-6:k]=='</div>', s[k-6:k]
    sal_html=s[j:k-6]
    s=s[:j]+'</div>'+sal_html+s[k:]
elif modo=='sube':  # de derecha a izquierda pero subiendo: el translateY del carro al revés
    i=s.index('@keyframes bzCarro{'); j=s.index('\n',i)
    s=s[:i]+re.sub(r'translate\(([-0-9.e]+)%,([-0-9.e]+)%\)',lambda m:f'translate({m.group(1)}%,{-float(m.group(2))}%)',s[i:j])+s[j:]
elif modo=='giro':  # el carro inclinado al revés (rotate con el signo cambiado), el resto igual
    i=s.index('@keyframes bzCarro{'); j=s.index('\n',i)
    s=s[:i]+re.sub(r'rotate\(([-0-9.e]+)deg\)',lambda m:f'rotate({-float(m.group(1))}deg)',s[i:j])+s[j:]
open(sal,'w',encoding='utf-8').write(s)
