from PIL import Image, ImageDraw, ImageFilter
import numpy as np
t=Image.open('/tmp/sf/trophy-cut.jpg').convert('RGB'); W,H=t.size; sc=W/1024
a=np.asarray(t).astype(float)
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
d.polygon([(p[0]*sc,p[1]*sc) for p in [(448,190),(582,190),(556,350),(486,350)]],fill=255)
m=np.asarray(m.filter(ImageFilter.GaussianBlur(6))).astype(float)/255
lum=a.mean(2,keepdims=True)/255
tint=np.clip((lum**1.15)*(np.array([232,178,64.])/255)*1.12*255,0,255)
a=a*(1-m[...,None]*.78)+tint*(m[...,None]*.78)
t=Image.fromarray(a.clip(0,255).astype('uint8'))
cw=int(H*0.80); x0=int(W*0.5-cw/2)
t=t.crop((x0,0,x0+cw,H)).resize((1000,int(1000*H/cw)),Image.LANCZOS); t.save('img/trophy.webp','WEBP',quality=84,method=6)
from PIL import ImageEnhance
p=Image.open('src/pen.jpg').convert('RGB'); a=np.asarray(p).astype(float)
L=a.mean(2,keepdims=True)
warm=np.concatenate([L*1.08,L*0.97,L*0.78],axis=2)
a=a*0.35+warm*0.65
p=Image.fromarray(a.clip(0,255).astype('uint8')); p=ImageEnhance.Brightness(p).enhance(.9)
p.save('img/pen.webp','WEBP',quality=80,method=6)
