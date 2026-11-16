import io,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,binary_dilation
BG={'day':(0xFB,0xF8,0xF1),'night':(0x27,0x2E,0x3D)}   # --card claro y oscuro de la app
def open_webp(raw): 
    im=Image.open(io.BytesIO(raw));im.load();return im.convert('RGBA')
def resize(im,w):
    if im.size[0]==w: return im
    h=max(1,round(im.size[1]*w/im.size[0]));return im.resize((w,h),Image.LANCZOS)
def composite(im,var):
    a=np.asarray(im,dtype=np.float64);al=a[...,3:4]/255.0;bg=np.array(BG[var],dtype=np.float64)
    return a[...,:3]*al+bg*(1-al), a[...,3]
def ssim_map(x,y,L=255.0):
    # SSIM estandar (Wang 2004): ventana gaussiana 11x11, sigma 1.5, K1=.01, K2=.03
    C1=(0.01*L)**2;C2=(0.03*L)**2
    f=lambda z:gaussian_filter(z,1.5,truncate=3.5,mode='reflect')
    mx,my=f(x),f(y);sxx=f(x*x)-mx*mx;syy=f(y*y)-my*my;sxy=f(x*y)-mx*my
    return ((2*mx*my+C1)*(2*sxy+C2))/((mx*mx+my*my+C1)*(sxx+syy+C2))
def compare(ref_im,cand_im,var,w):
    """ref y cand: RGBA PIL. Los dos se llevan a ancho w (la resolucion mostrada x 3) antes de medir."""
    r=resize(ref_im,w);c=resize(cand_im,w)
    if r.size!=c.size: c=c.resize(r.size,Image.LANCZOS)
    R,Ra=composite(r,var);C,Ca=composite(c,var)
    mask=binary_dilation(Ra>8,iterations=5)
    if mask.sum()<10: mask=np.ones_like(mask)
    sm=np.mean([ssim_map(R[...,i],C[...,i]) for i in range(3)],axis=0)
    sa=ssim_map(Ra,Ca)
    mse=((R-C)**2)[mask].mean() if mask.any() else 0.0
    psnr=99.0 if mse<1e-9 else 10*np.log10(255.0**2/mse)
    return dict(ssim_full=float(sm.mean()),ssim_obj=float(sm[mask].mean()),ssim_alpha=float(sa.mean()),
                ssim_obj_p1=float(np.percentile(sm[mask],1)),psnr_obj=float(psnr))
def decision(m): return min(m['ssim_obj'],m['ssim_alpha'])
def enc(im,w=None,q=85,lossless=False,near=None,aq=100,method=6):
    if w and im.size[0]!=w: im=resize(im,w)
    b=io.BytesIO()
    if lossless: im.save(b,'WEBP',lossless=True,quality=100,method=method,exact=False)
    else: im.save(b,'WEBP',quality=q,method=method,alpha_quality=aq,exact=False)
    return b.getvalue()
