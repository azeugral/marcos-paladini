"""Recorta as fotos do site na proporção exibida (2x), em webp."""
import os
from PIL import Image
C=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IG=os.path.join(C,'_ref','ig'); OLD=os.path.join(C,'_ref','site-antigo'); OUT=os.path.join(C,'site','img')
def crop(src,nome,ratio,cx=.5,cy=.5,w=None,box=None,q=86):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    W,H=im.size
    if W/H>ratio: nw,nh=int(H*ratio),H
    else: nw,nh=W,int(W/ratio)
    x=int(min(max(cx*W-nw/2,0),W-nw)); y=int(min(max(cy*H-nh/2,0),H-nh))
    im=im.crop((x,y,x+nw,y+nh))
    if w and im.width>w: im=im.resize((w,int(w/ratio)),Image.LANCZOS)
    im.save(os.path.join(OUT,nome+'.webp'),quality=q,method=6); print(nome,im.size)
crop(os.path.join(IG,'214_CvzVPwVLoW-.jpg'),'hero',4/5,w=1200)
crop(os.path.join(OLD,'DSC_0634-copiar.jpg'),'sobre',4/5,cx=.63,w=864)
crop(os.path.join(IG,'147_C9A2C9ABnvw.jpg'),'escritorio',4/5,cx=.55,w=900)
G=[('209_CzD9bokrHMe_1.jpg',.55,.5,'Palestra sobre o primeiro plenário do Júri · Petrolina (PE)'),
   ('033_DWFMcBxDd8p_1.jpg',.5,.5,'Imersão Criminal Player · Rio de Janeiro'),
   ('266_CkqNcBcrce9.jpg',.5,.5,'Júri em equipe, de toga, com a banca do escritório'),
   ('043_DUdZMmQDvud.jpg',.5,.35,'Na saída de mais um julgamento no TJRJ'),
   ('033_DWFMcBxDd8p_4.jpg',.72,.5,'Simulação de audiência na imersão'),
   ('284_ChuWWoyrV9H.jpg',.42,.55,'Congresso 200 Anos do Tribunal do Júri'),
   ('142_C-oGhsOB4_6.jpg',.5,.5,'Entre um júri e outro'),
   ('316_B9g-u_SB1aG_2.jpg',.5,.5,'Confraria Criminal · Academia do Júri')]
for i,(f,cx,cy,_) in enumerate(G,1): crop(os.path.join(IG,f),f'tribuna-{i}',4/5,cx,cy,w=720)
crop(os.path.join(IG,'214_CvzVPwVLoW-.jpg'),'og',1200/630,cy=.3,w=1200,q=82)
