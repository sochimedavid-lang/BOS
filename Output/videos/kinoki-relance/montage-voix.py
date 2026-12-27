# usage: mk.py 2|7 [sheet]   -> montage + textes ; 'sheet' = quelques images seulement
import sys,subprocess,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
V=sys.argv[1]; SHEET=len(sys.argv)>2; FPS=30; W,H=1080,1920
LIME=(166,245,20); WHITE=(255,255,255); DARK=(9,38,25); CREAM=(250,246,232)
F=lambda s:ImageFont.truetype("M.ttf",s)
# plan: (source, debut, fin, vitesse, crop x,y,w,h)
if V=="2":
    TOP=0
    VO=.10 # la voix demarre a 0,10 s ; coupes calees sur les mots
    B=[0,1.35,3.0,4.36,5.72,6.60,8.22,9.88,11.56,12.68]
    R=[(2,49.45,50.50,(62,0,596,1060)),(2,28.95,30.18,(124,0,596,1060)),(7,12.95,14.32,(110,0,503,895)),(2,9.72,10.95,(0,205,480,853)),
       (2,5.07,5.47,(190,262,450,800)),(2,26.85,28.60,(124,0,596,1060)),(2,29.05,30.18,(230,330,410,729)),(2,30.27,30.31,(0,0,596,1060)),(2,51.02,51.80,(62,0,596,1060))]
    fr_=[0]+[round((b+VO)*FPS) for b in B[1:]]
    S=[(a,b,c,(c-b)/((fr_[k+1]-fr_[k])/FPS),z) for k,(a,b,c,z) in enumerate(R)]
else:
    TOP=578
    S=[(7,17.55,18.40,.77,(0,0,720,895)),(2,28.95,30.18,.95,(0,150,720,895)),
       (7,12.92,14.35,.95,(0,0,720,895)),(7,11.36,12.72,1.0,(0,230,540,671)),(7,17.05,18.42,.72,(0,0,720,895)),
       (2,29.35,30.18,.80,(180,300,540,671)),(7,14.50,16.95,1.0,(0,0,720,895)),(7,41.48,42.85,.75,(0,0,720,895))]
durs=[round((b-a)/v*FPS) for _,a,b,v,_ in S]; cuts=[0]
for d in durs: cuts.append(cuts[-1]+d)
END=cuts[-1]; N=END+int(2.9*FPS); T=[c/FPS for c in cuts]
# textes : (t0,t1,[lignes de mots], '*' = vert)
if V=="2":
    HOOK=(0.0,T[2],["THE NIGHT FOOT","*RITUAL EVERYONE","ASKS ABOUT"])
    C=[(T[2],T[3],["Long day","on your *feet?"],[3.04,3.28,3.44,3.56,3.68]),(T[3],T[4],["*Clean, stick,"],[4.40,5.12]),(T[4],T[5],["*sleep."],[5.76]),
       (T[5],T[7],["It *darkens as it","reacts with *moisture","from your feet."],[6.64,6.8,7.4,7.52,7.8,8.08,8.24,8.8,8.96,9.16]),
       (T[7],T[8],["*Buy *1,","*Get *1 *Free."],[9.92,10.16,10.56,10.72,10.88]),(T[8],T[9],["Free","*delivery."],[11.6,11.84])]
else:
    HOOK=None
    C=[(0,T[2],["WHY DOES THIS PATCH","TURN *DARK","*OVERNIGHT?"]),(T[2],T[4],["Stick it on","at *night."]),(T[4],T[5],["Peel it off","in the *morning."]),
       (T[5],T[6],["*Look *at *that!"]),(T[6],T[7],["No magic: *moisture","from your feet reacts","with the *ingredients."]),
       (T[7],T[8],["*Buy *1, *Get *1 *Free.","Free delivery.","Pay when it arrives."])]
json.dump(dict(T=T,total=N/FPS,caps=[c[0] for c in C]),open(f"out/t{V}.json","w"))
VH=H-TOP
def shot(i):
    s,a,b,v,(x,y,w,h)=S[i]
    r=subprocess.run(["ffmpeg","-v","error","-threads","1","-ss",str(a),"-t",str(b-a+.2),"-i",f"src/c{s}.mp4","-vf",
      f"crop={w}:{h}:{x}:{y},setpts=(PTS-STARTPTS)/{v},fps={FPS}:round=down,scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.7,eq=saturation=1.06:contrast=1.03","-frames:v",str(durs[i]),"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,VH,W,3)
def word(t,size,col,stroke):
    f=F(size); l,tp,r,b=f.getbbox(t,stroke_width=stroke); asc,desc=f.getmetrics(); p=16
    im=Image.new("RGBA",(r-l+2*p,asc+desc+2*p)); d=ImageDraw.Draw(im)
    if stroke:
        sh=Image.new("RGBA",im.size); ImageDraw.Draw(sh).text((p-l,p+5),t,font=f,fill=(0,0,0,170),stroke_width=stroke,stroke_fill=(0,0,0,170))
        im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(5))); d=ImageDraw.Draw(im)
    d.text((p-l,p),t,font=f,fill=col+(255,),stroke_width=stroke,stroke_fill=(0,0,0,255)); return im,r-l,p
def fit(lines,mx,maxw):
    s=mx
    while max(F(s).getlength(x.replace("*","")) for x in lines)>maxw: s-=2
    return s
def lay(lines,size,cy,col,hl,stroke,cx=W//2,lh=1.12):
    out=[]; sp=F(size).getlength(" "); L=size*lh; y=cy-L*len(lines)/2; k=0
    for ln in lines:
        ws=ln.split(); tot=F(size).getlength(ln.replace("*","")); x=cx-tot/2
        for w in ws:
            c=hl if w[0]=="*" else col; w=w.lstrip("*"); im,_,p=word(w,size,c,stroke); adv=F(size).getlength(w)
            out.append((im,x+adv/2,y+L/2,k)); x+=adv+sp; k+=1
        y+=L
    return out
def pop(u): # ressort 0->1
    return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
def paste(fr,im,cx,cy,s=1.0,a=1.0):
    if s<=.05 or a<=.02: return
    if abs(s-1)>.004: im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BILINEAR)
    if a<1: im=im.copy(); im.putalpha(im.getchannel("A").point(lambda v:int(v*a)))
    fr.paste(im,(int(cx-im.width/2),int(cy-im.height/2)),im)
def pill(t,size,bg,fg,px=34,py=18):
    w=F(size).getlength(t); im=Image.new("RGBA",(int(w+2*px),int(size*1.0+2*py)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,im.width-1,im.height-1),im.height//2,fill=bg); d.text((im.width/2,im.height/2),t,font=F(size),fill=fg,anchor="mm"); return im
CY=1165 if V=="2" else 365
caps=[]
for a,b,l,WT in [(c+(None,))[:4] for c in C]:
    s=fit(l,92 if V=="2" else 84,930)
    caps.append((a,b,lay(l,s,CY,WHITE if V=="2" else CREAM,LIME,7 if V=="2" else 0),WT))
if HOOK:
    l=HOOK[2]; s=fit(l,82,880); hk=lay(l,s,400,WHITE,LIME,0); hw=max(F(s).getlength(x.replace("*","")) for x in l)
    hb=Image.new("RGBA",(int(hw+90),int(s*1.12*len(l)+60))); ImageDraw.Draw(hb).rounded_rectangle((0,0,hb.width-1,hb.height-1),34,fill=(0,0,0,225))
# carte de fin
box=Image.open("out/end.png").convert("RGB").crop((222,228,497,602)).resize((495,673),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60))
m=Image.new("L",box.size); ImageDraw.Draw(m).rounded_rectangle((0,0,box.width-1,box.height-1),14,fill=255); box=box.convert("RGBA"); box.putalpha(m)
def rays(): 
    im=Image.new("RGBA",(1500,1500)); d=ImageDraw.Draw(im)
    for k in range(0,360,20): d.pieslice((0,0,1499,1499),k,k+9,fill=LIME+(26,))
    return im
RAY=rays()
EL=[("ray",0),("box",.05),("name",.22),("sub",.32),("b1",.45),("p1",.6),("p2",.68),("cta",.85)]
nm=lay(["KINOKI"],120,1010,WHITE,LIME,0)[0][0]; sb=[lay([x],46,0,CREAM,LIME,0) for x in ("Foot patches for","your bedtime routine")]
def line(t,s,c): 
    f=F(s); im=Image.new("RGBA",(int(f.getlength(t))+20,int(s*1.4))); ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c+(255,),anchor="mm"); return im
s1,s2=line("Foot patches for",46,CREAM),line("your bedtime routine",46,CREAM); nm=line("KINOKI",120,WHITE)
b1=pill("BUY 1, GET 1 FREE",58,LIME+(255,),DARK+(255,)); p1=pill("Free delivery",38,(255,255,255,255),DARK+(255,),30,18); p2=pill("Pay when it arrives",38,(255,255,255,255),DARK+(255,),30,18)
ct=pill("ORDER NOW",64,(31,158,84,255),WHITE+(255,),70,30)
def endcard(n):
    t=n/FPS; fr=Image.new("RGB",(W,H),DARK)
    paste(fr,RAY.rotate(t*9),W/2,620); g=lambda d:pop(t-d)
    paste(fr,box,W/2,605,g(.05)); paste(fr,nm,W/2,1025,g(.22)); paste(fr,s1,W/2,1122,g(.32)); paste(fr,s2,W/2,1178,g(.32))
    paste(fr,b1,W/2,1288,g(.45)); paste(fr,p1,W/2-235,1402,g(.6)); paste(fr,p2,W/2+180,1402,g(.68))
    paste(fr,ct,W/2,1530,g(.85)*(1+.03*max(0,math.sin((t-1.3)*7)) if t>1.3 else g(.85))); return fr
def night(isn): # pastille nuit / matin
    im=pill("      NIGHT" if isn else "      MORNING",40,(9,20,60,235) if isn else (255,196,37,245),(255,255,255,255) if isn else (60,35,0,255)); d=ImageDraw.Draw(im); y=im.height//2; x=58
    if isn:
        mo=Image.new("L",im.size); dd=ImageDraw.Draw(mo); dd.ellipse((x-20,y-20,x+20,y+20),fill=255); dd.ellipse((x-8,y-26,x+30,y+12),fill=0); im.paste((255,230,140,255),(0,0),mo)
    else:
        d.ellipse((x-12,y-12,x+12,y+12),fill=(60,35,0,255))
        for k in range(8): c,s=math.cos(k*math.pi/4),math.sin(k*math.pi/4); d.line((x+17*c,y+17*s,x+24*c,y+24*s),fill=(60,35,0,255),width=5)
    return im
NG,MO=night(True),night(False)
def frame(n,sh,i):
    if n>=END: return endcard(n-END)
    t=n/FPS; k=n-cuts[i]; a=sh[min(k,len(sh)-1)]; im=Image.fromarray(a)
    z=1+.05*k/max(1,durs[i])+.10*math.exp(-k/2.2)*(i>0); w,h=W/z,VH/z
    im=im.resize((W,VH),Image.BILINEAR,box=((W-w)/2,(VH-h)/2,(W+w)/2,(VH+h)/2))
    if TOP: fr=Image.new("RGB",(W,H),DARK); fr.paste(im,(0,TOP)); ImageDraw.Draw(fr).rectangle((0,TOP-8,W,TOP),fill=LIME)
    else: fr=im
    if HOOK and t<HOOK[1]:
        paste(fr,hb,W/2,400,.6+.4*pop(t+.5)); 
        for w_,x,y,q in hk: paste(fr,w_,x,y,1.0)
    for a0,b0,ws,WT in caps:
        if a0<=t<b0-1e-6:
            for w_,x,y,q in ws: paste(fr,w_,x,y,pop(t-(WT[q]+VO-.05) if WT else t-a0+(1.5 if a0==0 else 0)-q*.10))
    if V=="7":
        if T[2]<=t<T[4]: paste(fr,NG,170,TOP+75,pop(t-T[2]))
        if T[4]<=t<T[6]: paste(fr,MO,215,TOP+75,pop(t-T[4]))
    return fr
if SHEET:
    ims=[]
    for i in range(len(S)):
        sh=shot(i); print(i,"images",len(sh),"/",durs[i],"t=%.2f-%.2f"%(T[i],T[i+1]))
        for q in ((4,durs[i]-1)): ims.append(frame(cuts[i]+q,sh,i).resize((216,384)))
    ims+=[endcard(q).resize((216,384)) for q in (8,80)]
    s=Image.new("RGB",(216*9,384*3)); [s.paste(x,((j%9)*216,(j//9)*384)) for j,x in enumerate(ims)]; s.save(f"out/s{V}v.png"); print("total",N/FPS)
else:
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p","-threads","2",f"out/v{V}v.mp4"],stdin=subprocess.PIPE)
    for i in range(len(S)):
        sh=shot(i)
        for n in range(cuts[i],cuts[i+1]): p.stdin.write(frame(n,sh,i).tobytes())
    for n in range(END,N): p.stdin.write(endcard(n-END).tobytes())
    p.stdin.close(); p.wait(); print("rendu",V,N/FPS)
