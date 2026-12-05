import sys,glob,os
from PIL import Image, ImageOps, ImageDraw
fs=sorted(glob.glob(sys.argv[1]+'/*.JPG'))
th=[]
for f in fs:
    im=ImageOps.exif_transpose(Image.open(f)); im.thumbnail((200,200))
    c=Image.new('RGB',(200,215),'white'); c.paste(im,(0,0)); ImageDraw.Draw(c).text((2,202),os.path.basename(f)[4:8]+' %dx%d'%Image.open(f).size,fill='black'); th.append(c)
cols=10; rows=(len(th)+cols-1)//cols
S=Image.new('RGB',(cols*200,rows*215),'white')
for i,t in enumerate(th): S.paste(t,((i%cols)*200,(i//cols)*215))
S.save(sys.argv[2])
