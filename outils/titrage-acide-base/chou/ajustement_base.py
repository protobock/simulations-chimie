import numpy as np,colour
from modele import wl,W,M
from scipy.optimize import minimize
def band(l,sr=30,sl=55): return np.where(wl<l,np.exp(-.5*((wl-l)/sl)**2),np.exp(-.5*((wl-l)/sr)**2))
def fr(z,pH):
    s=[1/(1+10**(((a+b)/2-pH)*2/(b-a))) for a,b in z];f=[];acc=1
    for k in range(len(s)):f.append(acc*(1-s[k]));acc*=s[k]
    f.append(acc);return f
lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def rgb_lin(A):
    xyz=(W*(10**-A)[:,None]).sum(0);return np.clip(M@xyz,0,1)
tgt={3:'d66ea1',4:'cb88b5',5:'cda5c3',6:'bdadc0',7:'909fad',8:'578581',9:'417961',10:'719758',11:'9eb25f'}
tl={p:colour.XYZ_to_Lab(colour.sRGB_to_XYZ(np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]))) for p,h in tgt.items()}
base={'non':(.17,[[3.0,4.6],[5.8,7.0],[7.2,8.4],[9.5,11.5]],[[(520,1,40)],[],[(575,.7,40)],[(595,1.1,45)],[(415,1,55)]]),
 'mono':(.35,[[3.2,5.0],[5.6,6.8],[6.8,8.0],[9.6,11.6]],[[(524,1,40)],[(545,.35,40)],[(575,.8,40)],[(600,1.2,45)],[(415,1,55)]]),
 'di':(.48,[[3.5,5.5],[5.5,6.7],[6.6,7.8],[9.8,11.8]],[[(532,1,40)],[(555,.6,40)],[(580,.9,40)],[(615,1.3,45)],[(415,1,55)]])}
def model(x):
    k,s1,s3,s4,w4,ec,em,lc=x
    fams={}
    for n,(a,z,f) in base.items():
        z=[[z[0][0]+s1,z[0][1]+s1],z[1],[z[2][0]+s3,z[2][1]+s3],[(z[3][0]+z[3][1])/2+s4-w4/2,(z[3][0]+z[3][1])/2+s4+w4/2]]
        f=[f[0],[(l,e*em,sr) for l,e,sr in f[1]],f[2],f[3],[(lc,ec,55)]]
        fams[n]=(a,z,f)
    return fams
def A(fams,pH,k):
    a=np.zeros(len(wl))
    for n,(sh,z,f) in fams.items():
        for w,b in zip(fr(z,pH),f):
            for l,e,sr in b:a+=k*sh*w*e*band(l,sr)
    return a
def lab(A):
    rgb=rgb_lin(A);return colour.XYZ_to_Lab(colour.RGB_to_XYZ(rgb,colour.RGB_COLOURSPACES['sRGB'],apply_cctf_decoding=False))
def cost(x):
    fams=model(x);return sum(np.sum((lab(A(fams,p,x[0]))-tl[p])**2) for p in tgt)
x0=[1.6,0,0,0,2,1,1,415]
b=[(.2,3),(-1.5,1.5),(-1.5,1.5),(-3.5,1),(1,4),(.3,3),(.3,3),(400,440)]
r=minimize(cost,x0,bounds=b,method='L-BFGS-B');print(r.x.round(3),r.fun**.5/3)
x=r.x;fams=model(x)
def hexA(Aa):
    rgb=rgb_lin(Aa);g=np.where(rgb<=.0031308,12.92*rgb,1.055*rgb**(1/2.4)-.055);return '#'+''.join('%02x'%int(round(255*v)) for v in g)
for p in range(1,15):print(p,hexA(A(fams,p,x[0])),tgt.get(p,''))
for p in tgt:print(p,round(float(np.linalg.norm(lab(A(fams,p,x[0]))-tl[p])),1))
import json;json.dump({'x':list(x),'fams':{n:[a,z,f] for n,(a,z,f) in fams.items()}},open('fit.json','w'))
