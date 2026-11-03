from PIL import Image,ImageDraw,ImageFont,ImageStat
import sys,json
S='/tmp/claude-0/-home-user-Homecoming/fc7b2c2b-ed2b-518a-a9f8-0a0442eba799/scratchpad/weave3'
DIA={'c5_caja':.66,'c6_plan':.88,'c7_bolsas':.62,'c8_envuelto':.72,'c9_carrito':.55,'t10_farmacia':.68,'t11_facturas':.50,'t12b_sin_tarjeta':.55,'p7_ampliacion':.30,'p8b_pulperia_frente':.72,'p9_techo':.38}
NOC=json.loads(sys.argv[1]) if len(sys.argv)>1 else dict(DIA)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=408;Hb=118;G=10
T=Image.new('RGB',(2*W+3*G,len(DIA)*(Hb+34)+G),'#F6F1E7');d=ImageDraw.Draw(T)
for i,k in enumerate(DIA):
  y0=G+i*(Hb+34);d.text((G,y0),f'{k}  día {round(DIA[k]*100)}%  noche {round(NOC[k]*100)}%',fill='#252B3A',font=f)
  for j,(src,p) in enumerate([('out',DIA[k]),('noche',NOC[k])]):
    im=Image.open(f'{S}/{src}/{k}.png').convert('RGB');h=round(im.height*W/im.width);im=im.resize((W,h),Image.LANCZOS);y=round(p*(h-Hb))
    b=im.crop((0,y,W,y+Hb));T.paste(b,(G+j*(W+G),y0+28))
    g=b.convert('L');st=[ImageStat.Stat(g.crop((0,r,W,r+1))).stddev[0] for r in range(Hb)]
    top=next((r for r,s in enumerate(st) if s>=3),Hb);bot=next((r for r,s in enumerate(reversed(st)) if s>=3),Hb)
    if top>2 or bot>2: print('LISO',k,src,top,bot)
T.save(S+'/hoja_bandas.png');print(T.size)
