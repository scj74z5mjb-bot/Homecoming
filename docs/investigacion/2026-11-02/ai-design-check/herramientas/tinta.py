# Caja de la tinta (píxeles distintos del fondo) dentro de un rectángulo de la captura.
def ink(img,rect,dpr,top):
  if not rect: return None
  x0,y0,x1,y1=[round(v*dpr) for v in (rect[0],rect[1]-top,rect[2],rect[3]-top)]
  c=img.crop((max(0,x0),max(0,y0),x1,y1)).convert('RGB'); w,h=c.size
  if w<2 or h<2: return None
  bg=c.getpixel((w-1,0)) if True else None
  px=c.load(); ys=[];xs=[]
  for y in range(h):
    for x in range(w):
      p=px[x,y]
      if sum(abs(p[i]-bg[i]) for i in range(3))>90: ys.append(y); xs.append(x)
  if not ys: return None
  return [(x0+min(xs))/dpr,(y0+min(ys))/dpr+top,(x0+max(xs)+1)/dpr,(y0+max(ys)+1)/dpr+top]
