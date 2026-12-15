import numpy as np
from PIL import Image, ImageFilter
B='/home/user/noname/day-01-perdon/assets/photo/base/'
im=Image.open(B+'fachada.jpg').convert('RGB'); W,H=im.size
a=np.asarray(im).astype(np.float32)/255
r,g,b=a[...,0],a[...,1],a[...,2]
L=0.3*r+0.55*g+0.15*b
yy,xx=np.mgrid[0:H,0:W]
# toldo: azul marino + el rombo, dentro de su franja
aw=((b>r+0.02)|((yy>230)&(yy<350)&(xx>590)&(xx<1010)))&(yy>178)&(yy<405)
aw=Image.fromarray((aw*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
aw=np.asarray(aw).astype(np.float32)[...,None]/255
bw=np.clip((L-0.03)/0.85,0,1)**1.1
bw=np.repeat(bw[...,None],3,-1)
# luz del toldo, sin el rombo: suavizar la luminancia
L2=L.copy(); dia=(yy>230)&(yy<350)&(xx>590)&(xx<1010); L2[dia]=np.median(L[(yy>200)&(yy<380)&(b>r+0.02)])
Ls=np.asarray(Image.fromarray((L2*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
ref=np.median(Ls[(yy>200)&(yy<380)&(b>r+0.02)])
hf=np.where(dia,0,L-Ls)
shade=np.clip(0.72*Ls/ref+hf*1.5,0.25,1.05)[...,None]
cz=np.array([0xC8,0x10,0x2E])/255
out=bw*(1-aw)+np.clip(cz*shade*0.95,0,1)*aw
rng=np.random.default_rng(2); out=np.clip(out+rng.normal(0,0.025,out.shape[:2])[...,None],0,1)
Image.fromarray((out*255).astype(np.uint8)).save('/home/user/noname/day-01-perdon/assets/photo/base/fachada-perdon.jpg',quality=92)
