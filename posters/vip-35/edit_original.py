# Edit the coach's original VIP poster: replace product photos and redraw product names only.
from PIL import Image, ImageDraw, ImageFont
import sys
U='/root/.claude/uploads/cb5a4785-9d7d-580f-8330-3402fa3ffb34/'
LAYOUT={'landscape':dict(src=U+'719be08f-image.png',xs=[(114,693),(734,1311),(1352,1931),(1972,2549)],rows=[348,1228],bots=[857,1739],name_top=[895,1777],fs=70,cover=(14,56),out='vip-35-produk-jelas.png'),
        'portrait':dict(src=U+'6e780088-image.png',xs=[(82,557),(590,1063),(1096,1571),(1604,2077)],rows=[383,1081],bots=[751,1449],name_top=[785,1483],fs=57,cover=(12,45),out='vip-35-produk-jelas-potret.png')}
L=LAYOUT[sys.argv[1]]
im=Image.open(L['src']).convert('RGB')
xs,rows,bots,name_top=L['xs'],L['rows'],L['bots'],L['name_top']
x0,y0=xs[0][0],rows[0]
red=[(x,y) for y in range(y0,y0+140) for x in range(x0,x0+220) if (lambda p:p[0]>150 and p[1]<70 and p[2]<70)(im.getpixel((x,y)))]
OX0=min(p[0] for p in red)-x0;OY0=min(p[1] for p in red)-y0;OX1=max(p[0] for p in red)-x0;OY1=max(p[1] for p in red)-y0
# (file, name, height as fraction of panel, max width fraction)
P=[('f1-group','Formula 1',0.80,0.92),('pc-0242','Formula 3',0.58,0.95),('pc-0106','Teamix 100g',0.80,0.80),('pc-0006','Herbal Aloe',0.90,0.80),
   ('pc-0077','TC Formula',0.80,0.80),('pc-0065','Omega 3',0.80,0.80),('pc-3150','Niteworks',0.64,0.80),('pc-2864','Mixed Fibre',0.58,0.95)]
font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',L['fs'])
out=im.copy(); d=ImageDraw.Draw(out)
for idx,(f,name,hf,wf) in enumerate(P):
  r,c=divmod(idx,4); x0,x1=xs[c]; y0=rows[r]; y1=bots[r]; pw,ph=x1-x0+1,y1-y0+1
  bg=Image.new('RGB',(pw,ph)); px=bg.load(); cx,cy=pw/2,ph*0.45; md=((pw/2)**2+(ph*0.6)**2)**.5
  for y in range(ph):
    for x in range(pw):
      v=int(240-28*min(1,((x-cx)**2+(y-cy)**2)**.5/md)); px[x,y]=(v,v,v)
  prod=Image.open('img/'+f+'.png').convert('RGBA'); prod=prod.crop(prod.getbbox())
  s=min(wf*pw/prod.width,hf*ph/prod.height); prod=prod.resize((int(prod.width*s),int(prod.height*s)),Image.LANCZOS)
  bgA=bg.convert('RGBA'); bgA.alpha_composite(prod,(int((pw-prod.width)/2),min(int(ph*0.57-prod.height/2),int(ph*0.97-prod.height))))
  m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle([1,1,pw-2,ph+22],radius=22,fill=255)
  out.paste(bgA.convert('RGB'),(x0,y0),m)
  bx0,by0,bx1,by1=x0+OX0,y0+OY0,x0+OX1,y0+OY1
  # badge mask: per row, span between first and last red pixel (keeps white text, exact rounded shape)
  bx0,by0,bx1,by1=bx0-6,by0-6,bx1+6,by1+6
  bm=Image.new('L',(bx1-bx0+1,by1-by0+1),0); bp=bm.load()
  isred=lambda p:p[0]>120 and p[1]<80 and p[2]<80 and p[0]-p[1]>70
  for yy in range(by0,by1+1):
    xr=[xx for xx in range(bx0,bx1+1) if isred(im.getpixel((xx,yy)))]
    if xr:
      for xx in range(xr[0],xr[-1]+1): bp[xx-bx0,yy-by0]=255
  out.paste(im.crop((bx0,by0,bx1+1,by1+1)),(bx0,by0),bm)
  # product name: clear old, draw bolder & larger
  nt=name_top[r]
  d.rectangle([x0+16,nt-L['cover'][0],x1-12,nt+L['cover'][1]],fill=im.getpixel((x1-20,nt+10)))
  asc=font.getbbox('F')[1]
  lx=next(x for x in range(x0,x0+200) if any(sum(im.getpixel((x,y)))>600 for y in range(nt,nt+30)))
  d.text((lx,nt-5-asc),name,font=font,fill=(255,255,255),stroke_width=1,stroke_fill=(255,255,255))
out.save(L['out'])
