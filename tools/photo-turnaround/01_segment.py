import sys,glob,os,json,numpy as np,cv2
from PIL import Image, ImageOps
src=sys.argv[1]; out=sys.argv[2]; os.makedirs(out+'/masks',exist_ok=True)
res={}
for f in sorted(glob.glob(src+'/*.JPG')):
    n=int(os.path.basename(f)[4:8])
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    W,H=im.size; s=8
    a=np.array(im.resize((W//s,H//s),Image.LANCZOS))
    hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV)
    S=hsv[...,1].astype(int); V=hsv[...,2].astype(int)
    if n<=2902: m=(S<222)&(V>140)
    else: m=(V>140)|((hsv[...,0]<45)&(V>110))
    if n in (2940,2941,2942): m[:90,:]=False  # ceiling light streak
    m=m.astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    k,lab,st,cen=cv2.connectedComponentsWithStats(m)
    for j in range(1,k):
        if st[j,2]>3*st[j,3] and st[j,2]>40: st[j,4]=0  # long thin light streaks
    i=1+np.argmax(st[1:,4]); mm=(lab==i)
    # keep components near the main one
    x,y,w,h,_=st[i]
    keep=np.zeros_like(mm)
    for j in range(1,k):
        if st[j,4]>30 and not (st[j,2]>3*st[j,3] and st[j,2]>40):
            cx,cy=cen[j]
            if x-w*0.15<cx<x+w*1.15 and y-h*0.15<cy<y+h*1.15: keep|=(lab==j)
    ys,xs=np.nonzero(keep)
    cv2.imwrite(out+'/masks/%d.png'%n,keep.astype(np.uint8)*255)
    res[n]=dict(W=W,H=H,cx=float(xs.mean()*s),cy=float(ys.mean()*s),area=float(keep.sum()*s*s),
      bbox=[int(xs.min()*s),int(ys.min()*s),int(xs.max()*s),int(ys.max()*s)])
    print(n,W,H,int(res[n]['cx']),int(res[n]['cy']),int(res[n]['area']**.5),res[n]['bbox'])
json.dump(res,open(out+'/stats.json','w'))
