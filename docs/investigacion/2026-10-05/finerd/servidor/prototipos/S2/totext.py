import sys,re,html,os,glob
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
        if t in('p','div','li','h1','h2','h3','h4','tr','br','section'): s.o.append('\n')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
for f in glob.glob(sys.argv[1]+'/*.html'):
    p=P(); p.feed(open(f,errors='ignore').read())
    t=re.sub(r'\n\s*\n+','\n',html.unescape(''.join(p.o)))
    open(os.path.join(sys.argv[2],os.path.basename(f)[:-5]+'.txt'),'w').write(t)
