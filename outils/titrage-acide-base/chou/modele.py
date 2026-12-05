import colour,numpy as np,json
cmfs=colour.MSDS_CMFS['CIE 1931 2 Degree Standard Observer'];d65=colour.SDS_ILLUMINANTS['D65']
wl=np.arange(380,781,10);W=np.array([cmfs[w] for w in wl])*np.array([d65[w] for w in wl])[:,None];W/=W[:,1].sum()
M=np.array([[3.2406,-1.5372,-0.4986],[-0.9689,1.8758,0.0415],[0.0557,-0.2040,1.0570]])
def srgb(T):
    xyz=(W*T[:,None]).sum(0);rgb=M@xyz;rgb=np.clip(rgb,0,1)
    g=np.where(rgb<=.0031308,12.92*rgb,1.055*rgb**(1/2.4)-.055);return '#'+''.join('%02x'%round(255*v) for v in g)
# formes : liste de bandes (lambda, eps relatif) ; sigma commun
IND={
 'Violet de méthyle':{'s':38,'f':[[(420,.35)],[(420,.35),(625,.55)],[(590,1)]],'z':[[0,.8],[.8,1.6]]},
 'Bleu de thymol':{'s':40,'f':[[(545,1)],[(434,.38)],[(596,.98)]],'z':[[1.2,2.8],[8,9.6]]},
 'Rouge congo':{'s':50,'f':[[(568,1)],[(485,1)]],'z':[[3,5]]},
 'Méthylorange':{'s':45,'f':[[(502,1)],[(469,.73)]],'z':[[3.2,4.4]]},
 'Vert de bromocrésol':{'s':40,'f':[[(441,.48)],[(616,1)]],'z':[[3.9,5.7]]},
 'Rouge de méthyle':{'s':42,'f':[[(524,1)],[(432,.53)]],'z':[[4.7,6]]},
 'Alizarine':{'s':45,'f':[[(421,.37)],[(513,.41)],[(556,1)]],'z':[[5.6,7.2],[11,12.4]]},
 'Bleu de bromothymol':{'s':40,'f':[[(433,.57)],[(616,1)]],'z':[[5.9,7.8]]},
 'Rouge de phénol':{'s':40,'f':[[(432,.53)],[(558,1)]],'z':[[6.7,8.2]]},
 'Phénolphtaléine':{'s':38,'f':[[],[(553,1)]],'z':[[8.2,9.8]]},
 'Thymolphtaléine':{'s':45,'f':[[],[(594,1)]],'z':[[9.3,10.1]]},
 "Jaune d'alizarine":{'s':45,'f':[[(374,.7)],[(496,1)]],'z':[[10,11.9]]},
 "Carmin d'indigo":{'s':45,'f':[[(610,1)],[(451,.5)]],'z':[[12,13.9]]},
}
def fr(d,pH):
    s=[1/(1+10**((a+b)/2-pH)**1*0) for a,b in d['z']]
    s=[1/(1+10**(((a+b)/2-pH)*2/(b-a))) for a,b in d['z']]
    f=[];acc=1
    for k in range(len(s)+1):
        f.append(acc*(1-s[k]) if k<len(s) else acc);acc*= s[k] if k<len(s) else 1
    return f
def A(d,pH,amp):
    a=np.zeros(len(wl))
    for w,bands in zip(fr(d,pH),d['f']):
        for l,e in bands:a+=w*amp*e*np.exp(-.5*((wl-l)/d['s'])**2)
    return a
if __name__=='__main__':
  import sys;amp=float(sys.argv[1]) if len(sys.argv)>1 else .8
  for n,d in IND.items():print(f"{n:22s}",' '.join(srgb(10**-A(d,p,amp)) for p in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]))
