"""Ajuste les paramètres du jus de chou rouge sur les couleurs relevées sur les photos de Pascal (tubes pH 3–11, couleurs ramenées au fond blanc : variable tgt).
Lancer depuis outils/titrage-acide-base/chou : python3 ajuste_chou.py (nécessite colour-science, scipy, pillow). Écrit fit2.json ; facteur d intensité retenu = 1,6 × x[0]."""
import numpy as np,colour,json
exec(open('ajustement_base.py').read().split("x0=[")[0])
def hexA(Aa):
    rgb=rgb_lin(Aa);g=np.where(rgb<=.0031308,12.92*rgb,1.055*rgb**(1/2.4)-.055);return '#'+''.join('%02x'%int(round(255*v)) for v in g)
def model2(x):
    k,s1,s3,s4,w4,ec,em,lc,eb,eq,sb=x
    fams={}
    for n,(a,z,f) in base.items():
        z=[[z[0][0]+s1,z[0][1]+s1],z[1],[z[2][0]+s3,z[2][1]+s3],[(z[3][0]+z[3][1])/2+s4-w4/2,(z[3][0]+z[3][1])/2+s4+w4/2]]
        f=[f[0],[(l,e*em,sr) for l,e,sr in f[1]],[(l,e*eq,sr) for l,e,sr in f[2]],[(l,e*eb,sb) for l,e,sr in f[3]],[(lc,ec,55)]]
        fams[n]=(a,z,f)
    return fams
wL=np.array([.5,1,1])
def cost2(x):
    fams=model2(x);return sum(np.sum((wL*(lab(A(fams,p,x[0]))-tl[p]))**2) for p in tgt)
b=[(.2,3),(-1.5,1.5),(-1.5,1.5),(-3.5,1),(1,5),(.3,4),(.3,3),(400,440),(.5,4),(.3,3),(30,70)]
best=None
for k0 in [.6,1,1.6]:
  for s40 in [-2,-1]:
    x0=[k0,0,0,s40,3,1.5,1,415,1.5,1,45]
    r=minimize(cost2,x0,bounds=b,method='L-BFGS-B')
    if best is None or r.fun<best.fun:best=r
x=list(best.x);print(np.round(x,3),(best.fun/9)**.5)
fams=model2(x)
json.dump({'x':x,'fams':{n:[a,z,f] for n,(a,z,f) in fams.items()}},open('fit2.json','w'))
from PIL import Image,ImageDraw
im=Image.new('RGB',(14*45,70),'white');dr=ImageDraw.Draw(im)
for p in range(1,15):
    c=hexA(A(fams,p,x[0]));print(p,c,tgt.get(p,''))
    dr.rectangle([(p-1)*45,0,(p-1)*45+43,33],fill=c)
    if p in tgt: dr.rectangle([(p-1)*45,36,(p-1)*45+43,69],fill='#'+tgt[p])
im.save('cmp.png')
