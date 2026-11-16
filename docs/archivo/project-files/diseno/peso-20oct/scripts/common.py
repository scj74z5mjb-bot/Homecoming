import json,base64,io,re,hashlib,struct
BASE='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad'
SRC=BASE+'/bp/app/index.html'
def load(path=SRC):
    s=open(path,encoding='utf8').read()
    lines=s.split('\n')
    assert len(idx)==1
    big=lines[idx[0]]
    assert big.endswith('};')
    return s,lines,idx[0],obj
def blob(d):
    pre,b=d.split(',',1)
    assert pre=='data:image/webp;base64'
    return base64.b64decode(b)
def chunks(raw):
    # RIFF webp chunk list -> [(fourcc,size)]
    out=[];p=12
    while p<len(raw):
        cc=raw[p:p+4].decode('latin1');sz=struct.unpack('<I',raw[p+4:p+8])[0]
        out.append((cc,sz));p+=8+sz+(sz&1)
    return out
def rebuild(lines,idx,obj):
    # must reproduce the same JSON style as the original (compact, ensure_ascii irrelevant for base64)
    lines=list(lines)
    return '\n'.join(lines)
