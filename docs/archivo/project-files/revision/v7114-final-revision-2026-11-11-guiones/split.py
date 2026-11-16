import sys,re
# split long lines into tokens at ; and { } for finer diff; skip WEBP/FB_PHONE lines
src=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[]
for i,l in enumerate(src,1):
        out.append(f'{i}\t<<SKIPPED len={len(l)}>>'); continue
    if len(l)<=250:
        out.append(f'L\t{l}'); continue
    parts=re.split(r'(?<=;)|(?<=\{)|(?<=\})',l)
    buf=''
    for p in parts:
        buf+=p
        if len(buf)>=60:
            out.append('L\t'+buf); buf=''
    if buf: out.append('L\t'+buf)
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
