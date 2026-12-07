# Edit the coach's original VIP poster: replace product photos and redraw product names only.
from PIL import Image, ImageDraw, ImageFont
src='/root/.claude/uploads/cb5a4785-9d7d-580f-8330-3402fa3ffb34/719be08f-image.png'
im=Image.open(src).convert('RGB')
xs=[(114,693),(734,1311),(1352,1931),(1972,2549)]; rows=[348,1228]; bots=[857,1739]; name_top=[895,1777]
OX0,OY0,OX1,OY1=24,24,137,95   # badge box relative to photo panel
# (file, name, height as fraction of panel, max width fraction)
P=[('f1-group','Formula 1',0.80,0.92),('pc-0242','Formula 3',0.58,0.95),('pc-0106','Teamix 100g',0.80,0.80),('pc-0006','Herbal Aloe',0.90,0.80),
   ('pc-0077','TC Formula',0.80,0.80),('pc-0065','Omega 3',0.80,0.80),('pc-3150','Niteworks',0.64,0.80),('pc-2864','Mixed Fibre',0.58,0.95)]
font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',70)
out=im.copy(); d=ImageDraw.Draw(out)
for idx,(f,name,hf,wf) in enumerate(P):
  r,c=divmod(idx,4); x0,x1=xs[c]; y0=rows[r]; y1=bots[r]; pw,ph=x1-x0+1,y1-y0+1
  bg=Image.new('RGB',(pw,ph)); px=bg.load(); cx,cy=pw/2,ph*0.45; md=((pw/2)**2+(ph*0.6)**2)**.5
  for y in range(ph):
    for x in range(pw):
      v=int(240-28*min(1,((x-cx)**2+(y-cy)**2)**.5/md)); px[x,y]=(v,v,v)
  prod=Image.open('img/'+f+'.png').convert('RGBA'); prod=prod.crop(prod.getbbox())
  s=min(wf*pw/prod.width,hf*ph/prod.height); prod=prod.resize((int(prod.width*s),int(prod.height*s)),Image.LANCZOS)
  bgA=bg.convert('RGBA'); bgA.alpha_composite(prod,(int((pw-prod.width)/2),int(ph*0.57-prod.height/2)))
  m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle([1,1,pw-2,ph+22],radius=22,fill=255)
  out.paste(bgA.convert('RGB'),(x0,y0),m)
  bx0,by0,bx1,by1=x0+OX0,y0+OY0,x0+OX1,y0+OY1
  bm=Image.new('L',(bx1-bx0+1,by1-by0+1),0); ImageDraw.Draw(bm).rounded_rectangle([0,0,bx1-bx0,by1-by0],radius=12,fill=255)
  out.paste(im.crop((bx0,by0,bx1+1,by1+1)),(bx0,by0),bm)
  # product name: clear old, draw bolder & larger
  nt=name_top[r]
  d.rectangle([x0+20,nt-14,x1-12,nt+56],fill=(24,24,26))
  asc=font.getbbox('F')[1]
  d.text((x0+40,nt-6-asc),name,font=font,fill=(255,255,255),stroke_width=1,stroke_fill=(255,255,255))
out.save('vip-35-produk-jelas.png')
