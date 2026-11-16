# Control (tarea 4): copia ROTA con imagenes a 1x de su ancho mostrado. La medida tiene que dar SSIM bajo; si no, la medida no sirve.
import sys,os,json,base64,shutil,subprocess
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *;from medidas_lib import *
B='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/'
P=B+'peso/';disp=json.load(open(P+'inv/mostrado.json'))
s,lines,idx,obj=load();new=json.loads(json.dumps(obj))
ROTAS={'houseBase':340,'sunrise':470,'wallet':382,'hourglass':398,'umbrella':96,'key':96,'cards':340,'door':260}   # 1x del ancho mostrado en 440
for k,w in ROTAS.items():
    for v in obj[k]:
        im=open_webp(blob(obj[k][v]));b=enc(im,w=w,q=90);new[k][v]='data:image/webp;base64,'+base64.b64encode(b).decode()
os.makedirs(P+'copia_rota',exist_ok=True)
open(P+'copia_rota/index.html','w',encoding='utf8').write(rebuild(lines,idx,new))
for f in ('icons','stk'):
    if not os.path.exists(P+'copia_rota/'+f): shutil.copytree(B+'bp/app/'+f,P+'copia_rota/'+f)
print('rota lista')
