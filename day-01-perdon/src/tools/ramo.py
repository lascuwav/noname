import numpy as np
from PIL import Image, ImageFilter
B='/home/user/noname/day-01-perdon/assets/photo/base/'
im=Image.open(B+'ramo.jpg').convert('RGB'); W,H=im.size
a=np.asarray(im).astype(np.float32)/255
r,g,b=a[...,0],a[...,1],a[...,2]
mx=a.max(-1); mn=a.min(-1); s=(mx-mn)/(mx+1e-6); v=mx
yy,xx=np.mgrid[0:H,0:W]
paper=(s<0.16)&(v>0.70)
paper&=~((xx>1240)&(yy<760))           # valla
paper&=(yy<1800)
m=Image.fromarray((paper*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2.5))
m=np.asarray(m).astype(np.float32)/255
m*=np.where(yy>1050,0.55,1.0)          # papel de seda interior, más transparente
# patrón
pat=Image.open('pattern.png')  # node png.js ../../assets/hand/cien-veces-cereza.svg pattern.png 1500
.convert('RGBA')
pat=pat.resize((1000,round(pat.height*1000/pat.width)),Image.LANCZOS)
big=Image.new('RGBA',(W*2,H*2),(0,0,0,0))
for y0 in range(0,H*2,pat.height):
  for x0 in range(0,W*2,pat.width): big.paste(pat,(x0,y0))
big=big.filter(ImageFilter.GaussianBlur(0.7)).rotate(-14,resample=Image.BICUBIC).crop((W//2,H//2,W//2+W,H//2+H))
pa=np.asarray(big).astype(np.float32)/255
alpha=pa[...,3:4]*m[...,None]*0.85
ink=pa[...,:3]
out=a*(1-alpha)+(a*ink)*alpha          # multiplicar: la tinta se empapa del papel
# rosas rosas -> cereza
h=np.zeros_like(v); d=mx-mn+1e-6
h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
pink=((h>338)|(h<22))&(s>0.2)&(v>0.38)&(yy<1440)&(xx>250)&(xx<1350)
pm=Image.fromarray((pink*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
pm=np.asarray(pm).astype(np.float32)[...,None]/255
red=np.stack([out[...,0]*0.88,out[...,1]*0.2,out[...,2]*0.3],-1)
red=red*np.array([0.95,1,1])
out=out*(1-pm)+red*pm
Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(B+'ramo-perdon.jpg',quality=92)
