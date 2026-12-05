import sys,json,os,numpy as np,cv2
from PIL import Image, ImageOps
src,wd,outdir=sys.argv[1:4]
D=4; HALF=1950/D; OUT=800
ns=list(range(2903,2917))
ims=[];anc=[];bgs=[];dbg=[];rad=[];whs=[];feet=[];mats=[]
for n in ns:
    im=ImageOps.exif_transpose(Image.open(f'{src}/IMG_{n}.JPG')).convert('RGB')
    a=np.array(im.resize((im.width//D,im.height//D),Image.LANCZOS)); ims.append(a)
    m=cv2.imread(f'{wd}/masks/{n}.png',0); m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
    m=(cv2.GaussianBlur(m,(0,0),2)>127).astype(np.uint8)
    # fill holes
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); f=np.zeros_like(m); cv2.drawContours(f,cs,-1,1,-1)
    dt=cv2.distanceTransform(f,cv2.DIST_L2,5)
    core=dt>0.55*dt.max()
    ys,xs=np.nonzero(core); w=dt[core]
    anc.append(np.array([np.average(xs,weights=w),np.average(ys,weights=w)]))
    mb=cv2.dilate(m*255,np.ones((61,61),np.uint8)); bgs.append(np.median(a[mb==0],0))
    dbg.append((f,core)); rad.append(dt.max())
    big=cv2.dilate(f,np.ones((41,41),np.uint8))
    sm16=cv2.resize(a,(a.shape[1]//4,a.shape[0]//4),interpolation=cv2.INTER_AREA)
    bm16=cv2.resize(big,(sm16.shape[1],sm16.shape[0]),interpolation=cv2.INTER_NEAREST)
    fld=cv2.inpaint(sm16,bm16,9,cv2.INPAINT_TELEA)
    fld=cv2.GaussianBlur(fld.astype(np.float32),(0,0),6)
    fld=cv2.resize(fld,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
    lab=cv2.cvtColor(a,cv2.COLOR_RGB2LAB).astype(np.float32); labf=cv2.cvtColor(np.clip(fld,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32)
    dist=np.sqrt(((lab-labf)**2).sum(2))
    mm=(dist>16).astype(np.uint8)
    mm&=cv2.dilate(f,np.ones((9,9),np.uint8))
    rw0=f.sum(1); fy=np.nonzero(rw0>0.45*rw0.max())[0].max()
    mm=cv2.morphologyEx(mm,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    k2,l2,st2,_=cv2.connectedComponentsWithStats(mm)
    keep=np.zeros_like(mm)
    for j in range(1,k2):
        if st2[j,4]>40: keep[l2==j]=1
    inv=(1-keep).astype(np.uint8); k3,l3,st3,_=cv2.connectedComponentsWithStats(inv)
    for j in range(1,k3):
        if st3[j,4]<300: keep[l3==j]=1
    R=cv2.dilate(np.maximum(keep,f),np.ones((9,9),np.uint8)).astype(np.float32)
    R=np.clip(cv2.GaussianBlur(R,(0,0),3)*1.6,0,1)
    mats.append(R)
    bmed=np.median(a[big==0],0)
    fl=a.astype(np.float32)-0.85*(fld-bmed)          # even out backdrop lighting (no replacement)
    sm=cv2.GaussianBlur(fl,(0,0),3)
    w=np.clip((14-dist)/10,0,1)*0.8                    # smooth only where it is clearly backdrop
    prot=cv2.dilate(np.maximum(keep,f),np.ones((15,15),np.uint8)).astype(np.float32)
    prot=cv2.GaussianBlur(prot,(0,0),4); w=w*(1-np.clip(prot*1.5,0,1))   # never touch the robot
    w=cv2.GaussianBlur(w,(0,0),2)[...,None]
    ims[-1]=np.clip(fl+w*(sm-fl),0,255)
    rw=f.sum(1); ys_ok=np.nonzero(rw>0.45*rw.max())[0]; feet.append(ys_ok.max())
    fe=cv2.erode(f,np.ones((9,9),np.uint8)).astype(bool)
    px=a[fe].astype(np.float32); lum=px.mean(1)
    whs.append(px[(lum>np.percentile(lum,60))&(lum<np.percentile(lum,95))].mean(0))
anc=np.array(anc)
ext=[]
for (f,c),p in zip(dbg,anc):
    ys,xs=np.nonzero(f); ext.append([p[1]-ys.min(), ys.max()-p[1], p[0]-xs.min(), xs.max()-p[0]])
ext=np.array(ext); feet=np.array(feet,float); print('feet-anchor',np.round(feet-anc[:,1]).astype(int).tolist())
anc[:,1]=feet-np.median(feet-anc[:,1])
ext=[]
for (f,c),p in zip(dbg,anc):
    ys,xs=np.nonzero(f); ext.append([p[1]-ys.min(), ys.max()-p[1], p[0]-xs.min(), xs.max()-p[0]])
ext=np.array(ext); print('up down left right max', ext.max(0).astype(int))
UP=ext[:,0].max()*1.08; DOWN=ext[:,1].max()*1.12
SIDE=max(ext[:,2].max(),ext[:,3].max())*1.08
HALF=max((UP+DOWN)/2, SIDE)*1.3   # square window, wider blue border
YOFF=(UP-DOWN)/2              # shift window up so wings fit
print('HALF',HALF,'YOFF',YOFF)
from scipy.ndimage import median_filter,gaussian_filter1d
rad=np.array(rad); r=gaussian_filter1d(median_filter(rad,3,mode='nearest'),1,mode='nearest')
sc=np.ones(len(rad))
print('scale',np.round(sc,2).tolist())
print(np.round(np.diff(anc,axis=0)).astype(int).tolist())
frames=[]
for a,p,b,s,mt in zip(ims,anc,bgs,sc,mats):
    k=OUT/(2*HALF)*s
    M=np.float32([[k,0,OUT/2-k*p[0]],[0,k,OUT/2-k*(p[1]-YOFF)]])
    fr=cv2.warpAffine(a.astype(np.float32),M,(OUT,OUT),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(x) for x in b))
    va=cv2.warpAffine(np.ones(a.shape[:2],np.float32),M,(OUT,OUT),borderValue=0)
    if va.min()<1:
        fe=np.clip((cv2.GaussianBlur(va,(0,0),18)-0.5)*2,0,1)*va; fr=fr*fe[...,None]+b*(1-fe[...,None])
    al=cv2.warpAffine(mt,M,(OUT,OUT),flags=cv2.INTER_LINEAR,borderValue=0)
    al=cv2.GaussianBlur(al,(0,0),0.9); frames.append((fr,al))
rb=np.median(np.array(bgs),0); rw=np.median(np.array(whs),0); out=[]
for (fr,al),b,w in zip(frames,bgs,whs):
    g=np.clip((rw-rb)/np.maximum(w-b,1),0.7,1.4); c=rb-g*b
    cc=fr*g+c; al=al[...,None]
    out.append(Image.fromarray(np.clip(cc,0,255).astype(np.uint8)))
[o.save(f'{wd}/f360_{i:02d}.png') for i,o in enumerate(out)]
print('bg',np.round(np.array(bgs)).astype(int).tolist()); print('white',np.round(np.array(whs)).astype(int).tolist())
sm=[o.resize((OUT//4,OUT//4)) for o in out]; mont=Image.new('RGB',(OUT//4*len(sm),OUT//4))
for i,o in enumerate(sm): mont.paste(o,(i*OUT//4,0))
pal=mont.quantize(256,method=Image.Quantize.MEDIANCUT)
q=[o.quantize(palette=pal,dither=Image.Dither.FLOYDSTEINBERG) for o in out]
q[0].save(f'{outdir}/robot-blue-360.gif',save_all=True,append_images=q[1:],duration=200,loop=0)
st=Image.new('RGB',(10*160,((len(out)+9)//10)*160))
for i,o in enumerate(out):
    t=np.array(o.resize((160,160))); cv2.drawMarker(t,(80,80),(0,255,0),cv2.MARKER_CROSS,14,1); st.paste(Image.fromarray(t),((i%10)*160,(i//10)*160))
st.save(f'{wd}/body-360.jpg')
# debug: core overlay
dd=Image.new('L',(10*195,5*135))
for i,(f,c) in enumerate(dbg):
    v=(f*120+c*135).astype(np.uint8); im=Image.fromarray(v); im.thumbnail((190,130)); dd.paste(im,((i%10)*195,(i//10)*135))
dd.save(f'{wd}/core-360.png')
print(os.path.getsize(f'{outdir}/robot-blue-360.gif')//1024,'KB')
