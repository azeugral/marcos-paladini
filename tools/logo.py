"""Vetoriza a logo Porcaro e Paladini (x4 do PNG do site antigo): símbolo PP, script e linha."""
import os, numpy as np, potrace
from PIL import Image
from scipy import ndimage
C=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC=os.path.join(C,'_ref','marca','logo-x4.png'); OUT=os.path.join(C,'site','img')
a=np.asarray(Image.open(SRC).convert('RGB')).astype(np.float32)
lum=a.mean(-1)
ink=ndimage.gaussian_filter((255-lum)/255,1.2)>0.30
H,W=ink.shape
def trace(mask):
    pl=potrace.Bitmap(~mask).trace(turdsize=20,alphamax=1.0,opticurve=True,opttolerance=0.2)
    f=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
    out=[]
    for c in pl:
        s=c.start_point;d=[f"M{f(s.x)} {f(s.y)}"]
        for g in c.segments:
            d.append(f"L{f(g.c.x)} {f(g.c.y)}L{f(g.end_point.x)} {f(g.end_point.y)}" if g.is_corner else f"C{f(g.c1.x)} {f(g.c1.y)} {f(g.c2.x)} {f(g.c2.y)} {f(g.end_point.x)} {f(g.end_point.y)}")
        d.append('Z');out.append(''.join(d))
    return ''.join(out)
def bbox(m,pad=12):
    ys,xs=np.nonzero(m);return xs.min()-pad,ys.min()-pad,xs.max()-xs.min()+2*pad,ys.max()-ys.min()+2*pad
cols=np.nonzero(ink.any(0))[0]
# símbolo = bloco de colunas à esquerda até o 1º vão largo
gaps=np.diff(cols);cut=cols[np.argmax(gaps>40)]+1
sym=ink.copy();sym[:,cut:]=False
txt=ink.copy();txt[:,:cut]=False
rows=np.nonzero(txt.any(1))[0];rg=np.diff(rows);rcut=rows[np.argmax(rg>8)]+1 if (rg>8).any() else H
txt[rcut:,:]=False
full=sym|txt
for nome,m in [('pp',sym),('logo',full),('escrita',txt)]:
    x,y,w,h=bbox(m)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><path fill="currentColor" fill-rule="evenodd" d="{trace(m)}"/></svg>'
    open(os.path.join(OUT,nome+'.svg'),'w').write(svg); print(nome,w,h,len(svg))
# favicon: símbolo em gelo sobre azul-noite
x,y,w,h=bbox(sym,20); s=max(w,h)
icon=Image.new('RGB',(s,s),(11,19,34))
m=Image.fromarray((sym*255).astype(np.uint8)).crop((x,y,x+w,y+h))
icon.paste((230,235,241),((s-w)//2,(s-h)//2),m)
for n in (32,180,192): icon.resize((n,n),Image.LANCZOS).save(os.path.join(OUT,f'icon-{n}.png'))

# versão encorpada da escrita para tamanhos pequenos (barra do topo): traço engrossado antes do potrace
from scipy.ndimage import binary_dilation
for nome,it in [('escrita-forte',4)]:
    m=binary_dilation(txt,iterations=it)
    x,y,w,h=bbox(m)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><path fill="currentColor" fill-rule="evenodd" d="{trace(m)}"/></svg>'
    open(os.path.join(OUT,nome+'.svg'),'w').write(svg); print(nome,w,h)
