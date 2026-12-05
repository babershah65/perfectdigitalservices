# -*- coding: utf-8 -*-
"""Generates the decorative SVG illustrations in assets/img. Run: python3 tools/art.py"""
import os,math
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"assets","img")
os.makedirs(OUT,exist_ok=True)
C1,C2,C3="#2fd0ff","#2b8cff","#9b5cff"; NV="#07102a"
n=[0]
def R(x,y,w,h,r=0,f="#fff",op=1,st=None,sw=1):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"%s%s/>'%(x,y,w,h,r,f,' opacity="%s"'%op if op!=1 else "",' stroke="%s" stroke-width="%s"'%(st,sw) if st else "")
def B(x,y,w,h=6,op=.25,f="#fff"): return R(x,y,w,h,h/2,f,op)
def O(cx,cy,r,f="#fff",op=1,st=None,sw=1): return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"%s%s/>'%(cx,cy,r,f,' opacity="%s"'%op if op!=1 else "",' stroke="%s" stroke-width="%s"'%(st,sw) if st else "")
def star(cx,cy,r,f="#ffc857"):
    p=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.42; p.append("%.1f,%.1f"%(cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return '<polygon points="%s" fill="%s"/>'%(" ".join(p),f)
def spark(cx,cy,r,f="#fff"):
    return '<path d="M%.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fZ" fill="%s"/>'%(cx,cy-r,cx,cy,cx+r,cy,cx,cy,cx,cy+r,cx,cy,cx-r,cy,cx,cy,cx,cy-r,f)
def card(x,y,w,h,inner="",r=14): return R(x,y,w,h,r,"#0b1436",.94,"#3b56b3",1)+inner
def chart_bars(x,y,w,h,vals,gap=6,f="url(#g)"):
    bw=(w-gap*(len(vals)-1))/len(vals); return "".join(R(x+i*(bw+gap),y+h-h*v,bw,h*v,3,f,.95) for i,v in enumerate(vals))
def chart_line(x,y,w,h,vals,col="url(#gh)",area=True,sw=2.5):
    pts=[(x+i*w/(len(vals)-1),y+h-h*v) for i,v in enumerate(vals)]
    d="M"+" L".join("%.1f %.1f"%p for p in pts)
    a='<path d="%s L%.1f %.1f L%.1f %.1f Z" fill="url(#ga)"/>'%(d,x+w,y+h,x,y+h) if area else ""
    return a+'<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'%(d,col,sw)
# ---- devices
def laptop(x,y,w,screen):
    n[0]+=1;k=n[0];h=w*.644;ins=w*.025;sw=w-2*ins;s=sw/560;sh=350*s
    return ('<g transform="translate(%.1f %.1f)"><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#000" opacity=".4"/>'%(x,y,w/2,h+w*.045,w*.58,w*.03)
    +R(0,0,w,h,w*.03,"#0d1738",1,"#4663c8",1.3)
    +'<clipPath id="c%d"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f"/></clipPath>'%(k,ins,ins,sw,sh,w*.012)
    +'<g clip-path="url(#c%d)"><g transform="translate(%.1f %.1f) scale(%.4f)"><rect width="560" height="350" fill="%s"/>%s</g>'%(k,ins,ins,s,NV,screen)
    +'<path d="M%.1f %.1fH%.1fL%.1f %.1fH%.1fZ" fill="url(#gl)"/></g>'%(ins,ins,ins+sw*.62,ins+sw*.3,ins+sh,ins)
    +O(w/2,ins/2,1.6,"#6f86d6")
    +R(-w*.05,h,w*1.1,w*.034,w*.014,"url(#gb)",1,"#4663c8",1)+R(w*.41,h,w*.18,w*.014,w*.007,"#070e26")+'</g>')
def phone(x,y,w,screen,rot=0):
    n[0]+=1;k=n[0];h=w*2.05;ins=w*.045;sw=w-2*ins;s=sw/170;sh=340*s;oy=(h-sh)/2
    return ('<g transform="translate(%.1f %.1f) rotate(%s %.1f %.1f)"><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#000" opacity=".35"/>'%(x,y,rot,w/2,h/2,w/2,h+6,w*.5,w*.06)
    +R(0,0,w,h,w*.17,"#0d1738",1,"#5671d6",1.6)+R(w-1.5,h*.2,3,h*.1,1.5,"#4663c8")
    +'<clipPath id="c%d"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f"/></clipPath>'%(k,ins,oy,sw,sh,w*.13)
    +'<g clip-path="url(#c%d)"><g transform="translate(%.1f %.1f) scale(%.4f)"><rect width="170" height="340" fill="%s"/>%s</g>'%(k,ins,oy,s,NV,screen)
    +'<path d="M%.1f %.1fH%.1fL%.1f %.1fH%.1fZ" fill="url(#gl)"/></g>'%(ins,oy,ins+sw*.8,ins+sw*.2,oy+sh,ins)
    +R(w*.36,oy+w*.03,w*.28,w*.05,w*.025,"#02050f")+'</g>')
# ---- laptop screens (560x350)
def s_web():
    return (R(0,0,560,34,0,"#fff",.05)+O(24,17,7,"url(#g)")+B(58,14,40,6,.35)+B(380,14,36,6)+B(426,14,36,6)+B(472,14,36,6)+R(514,8,36,18,9,"url(#gh)")
    +B(36,70,230,16,.92)+B(36,96,180,16,.92)+B(36,130,250,7,.3)+B(36,144,210,7,.3)+R(36,168,96,28,14,"url(#gh)")+R(144,168,86,28,14,"none",1,"#6f86d6",1.3)
    +R(318,56,206,154,16,"url(#g)",.9)+O(420,133,46,"none",1,"#fff",2)+'<ellipse cx="420" cy="133" rx="46" ry="16" fill="none" stroke="#fff" stroke-width="1.5" opacity=".7"/>'+'<path d="M420 87V179" stroke="#fff" stroke-width="1.5" opacity=".7"/>'
    +"".join(R(36+i*166,236,156,92,12,"#fff",.06,"#3b56b3",1)+R(50+i*166,250,24,24,7,"url(#g)")+B(50+i*166,288,100,7,.6)+B(50+i*166,304,120,6,.25) for i in range(3)))
def s_dash():
    return (R(0,0,96,350,0,"#fff",.04)+O(26,26,9,"url(#g)")+"".join(R(14,64+i*34,68,20,6,"url(#gh)" if i==0 else "#fff",.9 if i==0 else .08) for i in range(6))
    +B(116,22,120,10,.8)+R(470,16,74,22,11,"url(#gh)")
    +"".join(card(116+i*144,52,134,66,B(128+i*144,66,50,6,.4)+B(128+i*144,84,80,14,.9,"url(#gh)")+B(128+i*144,104,40,5,.25),10) for i in range(3))
    +card(116,130,268,206,B(130,144,80,7,.5)+chart_bars(132,170,236,140,[.4,.6,.5,.75,.55,.85,.7,.95,.8,.65,.9,.72]),12)
    +card(396,130,148,206,B(410,144,60,7,.5)+chart_line(410,176,120,70,[.2,.35,.3,.55,.5,.8,.95])+"".join(B(410,268+i*18,120-i*20,6,.2) for i in range(3)),12))
def s_seo():
    return (R(30,20,500,32,16,"#fff",.07,"#3b56b3",1)+O(52,36,7,"none",1,"#9fb3f0",2)+B(70,32,160,8,.35)
    +R(30,66,500,66,14,"url(#ga)",1,"#2b8cff",1.3)+spark(56,92,12,"#bfe9ff")+spark(76,82,5,"#c9b2ff")+B(82,88,260,8,.8)+B(46,108,420,6,.4)+B(46,120,360,6,.3)
    +"".join(R(30,148+i*62,300,54,10,"url(#ga)" if i==1 else "#fff",1 if i==1 else .05,"#2fd0ff" if i==1 else None,1.3)+B(44,158+i*62,70,5,.35)+B(44,170+i*62,200,9,.85,C2 if i!=1 else "#8fd6ff")+B(44,186+i*62,250,5,.28) for i in range(3))
    +O(318,175,0)+R(346,148,184,178,14,"#fff",.05,"#3b56b3",1)+B(360,164,80,7,.5)+chart_line(360,192,156,96,[.12,.2,.18,.35,.4,.62,.9])+'<path d="M486 214l12-16 12 16" fill="none" stroke="#38e8a6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
def s_mkt():
    fun="".join('<path d="M%.1f %.1fH%.1fL%.1f %.1fH%.1fZ" fill="url(#gh)" opacity="%.2f"/>'%(40+i*14,36+i*52,260-i*14,246-i*28-i*14*0,84+i*52,54+i*14+0,1-i*.18) for i in range(4))
    return (fun+"".join(B(60+i*8,52+i*52,120-i*20,6,.9) for i in range(4))
    +card(300,28,236,160,B(316,44,70,7,.5)+chart_line(316,70,204,92,[.3,.4,.35,.55,.5,.7,.85],"url(#gh)")+chart_line(316,70,204,92,[.2,.25,.3,.28,.4,.45,.55],"#9b5cff",False,2),12)
    +"".join(card(300+i*80,206,72,122,R(308+i*80,214,56,50,8,"url(#g)",.85)+B(308+i*80,274,50,5,.6)+B(308+i*80,286,40,5,.28)+O(318+i*80,310,5,"#ff6ec7")+O(334+i*80,310,5,"#fff",.4),10) for i in range(3))
    +card(36,260,230,68,O(62,294,14,"url(#g)")+B(86,282,120,7,.7)+B(86,298,150,5,.3),12))
def s_ai():
    cl=lambda d:'<path d="%s" fill="none" stroke="url(#gh)" stroke-width="2.5" stroke-dasharray="5 6" stroke-linecap="round"/>'%d
    return (cl("M150 175C190 175 190 175 230 175")+cl("M330 175C370 175 370 90 410 90")+cl("M330 175H410")+cl("M330 175C370 175 370 260 410 260")
    +card(30,138,120,74,R(44,152,30,30,9,"url(#g)")+'<path d="M62 158l-8 12h8l-3 10 10-14h-8z" fill="#fff"/>'+B(44,192,90,6,.5)+B(80,160,56,6,.35),12)
    +R(230,120,100,110,18,"url(#ga)",1,"#9b5cff",1.5)+spark(280,165,26,"#fff")+spark(306,138,9,"#8fe4ff")+B(250,205,60,6,.6)
    +"".join(card(410,y,124,56,R(422,y+14,26,26,8,"url(#g)",.9)+B(458,y+17,64,6,.6)+B(458,y+31,44,5,.25),12) for y in (62,148,232))
    +card(30,262,240,66,O(56,295,13,"url(#g)")+B(80,283,150,7,.6)+B(80,299,110,6,.3),12)+R(300,282,120,32,16,"url(#gh)",.9)+B(318,295,84,6,.9))
def s_design():
    sw=[C1,C2,C3,"#ff6ec7","#fff"]
    return (R(0,0,44,350,0,"#fff",.04)+"".join(R(10,24+i*40,24,24,7,"#fff",.09 if i else .3) for i in range(7))
    +R(70,24,300,302,12,"#f3f6ff")+O(150,100,38,"url(#g)")+O(188,100,38,"url(#g)",.7)+R(110,160,180,16,8,"#101a45")+R(110,188,130,9,4.5,"#6f7fb8")+R(110,210,200,9,4.5,"#c5cdea")+R(110,260,86,28,14,"url(#gh)")
    +R(392,24,150,302,12,"#fff",.05,"#3b56b3",1)+B(406,40,60,7,.5)+"".join(O(418+i*26,76,10,c) for i,c in enumerate(sw))
    +'<text x="406" y="136" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="34" fill="#fff">Aa</text>'+B(406,152,100,6,.4)+"".join(R(406,186+i*30,122,22,6,"#fff",.07)+O(418,197+i*30,5,c) for i,c in enumerate(sw[:4])))
def s_doc():
    return (R(0,0,100,350,0,"#fff",.04)+"".join(R(14,24+i*86,72,76,6,"#f3f6ff",1 if i==0 else .2) for i in range(4))
    +R(130,16,300,322,10,"#f3f6ff")+R(130,16,300,52,10,"url(#gh)")+B(150,34,120,10,.95)+B(150,50,80,6,.6)+"".join(R(150,86+i*14,260-(i%3)*40,6,3,"#9aa8d8",.8) for i in range(5))
    +R(150,170,120,70,8,"#e6ebfb")+chart_bars(160,184,100,44,[.4,.7,.5,.9,.6],5)+R(284,170,126,70,8,"#e6ebfb")+"".join(R(296,182+i*16,100,8,4,"#9aa8d8",.7) for i in range(3))
    +"".join(R(150,258+i*14,260-(i%2)*70,6,3,"#9aa8d8",.8) for i in range(4))
    +R(452,30,92,64,8,"#fff",.06,"#3b56b3",1)+R(462,42,40,6,3,"url(#gh)")+B(462,58,70,5,.3)+B(462,70,56,5,.3))
def s_rev():
    st=lambda x,y,r,k,gap: "".join(star(x+i*gap,y,r,"#ffc857" if i<k else "#3a4a85") for i in range(5))
    def rv(y,flag=False):
        return (R(236,y,298,80,12,"#fff",.06,"#ffb347" if flag else "#3b56b3",1.3 if flag else 1)+O(258,y+22,11,"url(#g)")+B(278,y+14,70,6,.7)+st(284,y+34,6,5 if not flag else 2,15)
        +B(252,y+50,240,5,.28)+B(252,y+62,190,5,.2)
        +(R(398,y+8,120,18,9,"#ffb347",.2,"#ffb347",1)+B(410,y+15,96,4,.8,"#ffd89a") if flag else R(450,y+54,70,18,9,"url(#gh)",.9)+B(462,y+61,46,4,.9)))
    return (R(0,0,560,32,0,"#fff",.05)+O(22,16,7,"url(#g)")+B(40,13,80,6,.4)+R(486,8,60,16,8,"url(#gh)")
    +card(16,46,206,282,B(32,62,90,7,.6)+st(44,98,11,5,24)+"".join(B(32,128+i*26,28,6,.5)+B(66,128+i*26,130*w,8,.3 if i else .9,"url(#gh)" if True else "#fff") for i,w in enumerate((.95,.6,.3,.15,.1)))+R(32,276,174,34,10,"url(#ga)",1,"#2b8cff",1)+B(44,290,100,6,.7),12)
    +rv(46)+rv(136,True)+rv(226))
# phone screens (170x340)
def p_app():
    return (R(0,0,170,50,0,"#fff",.05)+O(22,30,10,"url(#g)")+B(40,26,60,8,.7)+O(146,30,8,"#fff",.15)
    +R(14,60,142,90,16,"url(#g)",.92)+B(26,76,70,9,.95)+B(26,92,100,6,.6)+R(26,114,60,22,11,"#fff",.9)
    +"".join(R(14+(i%2)*74,164+(i//2)*58,68,50,12,"#fff",.07,"#3b56b3",1)+R(24+(i%2)*74,174+(i//2)*58,18,18,6,"url(#g)")+B(24+(i%2)*74,198+(i//2)*58,44,5,.4) for i in range(4))
    +R(0,290,170,50,0,"#fff",.06)+"".join(O(30+i*37,315,8,"url(#gh)" if i==0 else "#fff",1 if i==0 else .25) for i in range(4)))
def p_social():
    return (R(0,0,170,44,0,"#fff",.05)+O(20,24,9,"url(#g)")+B(36,20,50,7,.7)
    +R(10,52,150,150,12,"url(#g)",.9)+O(85,127,38,"none",1,"#fff",2)+O(85,127,18,"#fff",.25)
    +O(24,220,7,"#ff6ec7")+O(48,220,7,"#fff",.4)+O(70,220,7,"#fff",.4)+B(14,238,120,6,.6)+B(14,252,90,5,.25)
    +R(10,272,150,50,10,"#fff",.06)+B(22,284,90,6,.5)+B(22,298,60,5,.25))
def p_rev():
    st=lambda x,y,k: "".join(star(x+i*14,y,6,"#ffc857" if i<k else "#3a4a85") for i in range(5))
    return (R(0,0,170,44,0,"#fff",.05)+B(14,18,80,8,.7)
    +card(10,56,150,96,O(28,76,9,"url(#g)")+B(44,72,50,6,.6)+st(24,98,5)+B(20,112,120,5,.3)+B(20,124,90,5,.2)+R(20,134,60,12,6,"url(#gh)"),12)
    +R(10,166,150,108,12,"#fff",.06,"#38e8a6",1.2)+B(20,178,90,6,.6)+B(20,194,126,5,.3)+B(20,206,110,5,.3)+B(20,218,80,5,.3)+R(20,240,76,22,11,"#38e8a6",.9)
    +R(10,286,150,40,10,"#fff",.05)+B(22,302,100,6,.4))
# ---- scene scaffolding
def svg(body,label,wh=(800,520)):
    W,H=wh
    defs=('<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%(C1,C2,C3)
    +'<linearGradient id="gh" x1="0" x2="1"><stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%(C1,C2,C3)
    +'<linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity=".35"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>'%(C2,C3)
    +'<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    +'<linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22336f"/><stop offset="1" stop-color="#0b1334"/></linearGradient>'
    +'<radialGradient id="ra"><stop offset="0" stop-color="%s" stop-opacity=".5"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'%(C2,C2)
    +'<radialGradient id="rb"><stop offset="0" stop-color="%s" stop-opacity=".45"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'%(C3,C3)
    +'<pattern id="dt" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#6f86d6" opacity=".35"/></pattern></defs>')
    bg='<circle cx="%d" cy="%d" r="300" fill="url(#ra)"/><circle cx="%d" cy="%d" r="280" fill="url(#rb)"/><rect width="%d" height="%d" fill="url(#dt)" opacity=".55"/>'%(W*.25,H*.3,W*.8,H*.75,W,H)
    pill=R(22,H-44,150,26,13,"#fff",.06,"#3b56b3",1)+'<text x="97" y="%d" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="10" font-weight="700" letter-spacing="1.2" fill="#b9c6f5">%s</text>'%(H-27,label)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s%s%s%s</svg>'%(W,H,W,H,defs,bg,body,pill)
def save(name,body,label="CONCEPT MOCKUP"):
    s=svg(body,label); open(os.path.join(OUT,name+".svg"),"w",encoding="utf-8").write(s); print(name,len(s)//1024,"KB")
def desk(y=440): return R(40,y,720,5,2.5,"url(#gh)",.55)+'<ellipse cx="400" cy="%d" rx="330" ry="14" fill="#000" opacity=".25"/>'%(y+14)
def mug(x,y): return R(x,y,34,40,8,"#16245a",1,"#4663c8",1.2)+'<path d="M%d %dh8a9 9 0 0 1 0 18h-8" fill="none" stroke="#4663c8" stroke-width="3"/>'%(x+34,y+10)+R(x+4,y+4,26,5,2.5,"url(#gh)",.8)
def plant(x,y): return R(x,y,34,30,6,"#16245a",1,"#4663c8",1.2)+"".join('<path d="M%d %dq%d -50 %d -62" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'%(x+17,y,dx,dx+0,c) for dx,c in ((-24,C1),(0,C2),(24,C3)))+"".join(O(x+17+dx,y-62,6,c) for dx,c in ((-24,C1),(0,C2),(24,C3)))
def float_chip(x,y,w=128): return card(x,y,w,44,O(x+22,y+22,10,"url(#g)")+B(x+40,y+14,w-56,6,.6)+B(x+40,y+27,w-76,5,.28),12)
# ---- scenes
def build():
    save("home-workspace",desk()+laptop(130,110,470,s_web())+phone(560,170,150,p_app(),6)+card(40,70,170,100,B(56,86,60,6,.5)+chart_line(56,108,138,44,[.2,.4,.3,.6,.55,.85]),14)+float_chip(580,92,150)+mug(70,400)+plant(690,408))
    save("about-remote",desk()+laptop(170,120,440,"".join(R(14+(i%3)*182,16+(i//3)*166,170,154,12,"#fff",.06,"#3b56b3",1)+O(99+(i%3)*182,76+(i//3)*166,26,["url(#g)","url(#gh)","url(#g)","url(#gh)","url(#g)","url(#gh)"][i],.9)+R(63+(i%3)*182,110+(i//3)*166,72,40,20,["url(#gh)","url(#g)","url(#gh)","url(#g)","url(#gh)","url(#g)"][i],.5) for i in range(6)))
    +mug(110,400)+plant(690,408)+'<path d="M80 190C130 70 330 40 400 60C470 40 670 70 720 190" fill="none" stroke="url(#gh)" stroke-width="2" stroke-dasharray="3 8" stroke-linecap="round"/>'+"".join(O(x,y,7,c)+O(x,y,13,c,.2) for x,y,c in ((80,190,C1),(400,60,C2),(720,190,C3)))
    +card(40,230,120,44,O(62,252,8,"#38e8a6")+B(78,246,60,6,.6),12)+card(640,230,120,44,O(662,252,8,"#38e8a6")+B(678,246,60,6,.6),12),"ILLUSTRATION")
    save("svc-website-development",desk()+laptop(90,90,500,s_web())+phone(540,150,160,p_app(),5)+float_chip(40,60,140)+mug(60,400))
    save("svc-app-development",desk()+phone(150,70,170,p_app(),-5)+phone(340,40,190,p_social(),0)+phone(560,90,160,p_rev(),6)+float_chip(40,380,130)+float_chip(620,380,130))
    save("svc-custom-software",desk()+laptop(110,100,540,s_dash())+card(40,60,150,100,O(80,110,26,"none",1,"url(#gh)",9)+B(120,96,56,7,.6)+B(120,112,40,6,.3),14)+card(620,70,140,110,chart_bars(636,90,108,70,[.4,.7,.5,.9]),14)+plant(40,410))
    save("svc-seo-aeo-geo",desk()+laptop(90,100,520,s_seo())+card(560,60,200,92,spark(590,92,14,"#bfe9ff")+spark(612,78,6,"#c9b2ff")+B(612,90,116,7,.7)+B(576,116,150,5,.35)+B(576,128,120,5,.25),14)+float_chip(40,70,130)+mug(680,400))
    save("svc-digital-marketing",desk()+laptop(70,100,520,s_mkt())+phone(580,120,150,p_social(),5)+float_chip(40,60,140))
    save("svc-ai-automation",desk()+laptop(100,110,520,s_ai())+card(40,60,150,70,spark(76,95,18,"#fff")+B(104,84,64,6,.6)+B(104,98,44,5,.3),14)+card(610,60,150,70,O(646,95,14,"url(#g)")+B(670,84,70,6,.6)+B(670,98,50,5,.3),14)+plant(690,408))
    save("svc-graphic-design-branding",desk()+laptop(70,100,520,s_design())+'<g transform="rotate(8 650 300)">'+R(580,230,140,86,10,"#f3f6ff")+O(612,262,14,"url(#g)")+R(634,254,64,8,4,"#101a45")+R(634,270,44,6,3,"#9aa8d8")+R(594,292,100,6,3,"#c5cdea")+"</g>"+'<g transform="rotate(-6 660 150)">'+R(600,80,130,100,8,"url(#g)",.95)+O(650,120,20,"#fff",.9)+B(620,152,90,6,.8)+"</g>")
    save("svc-business-documents",desk()+laptop(100,100,520,s_doc())+'<g transform="rotate(-6 100 150)">'+R(40,70,120,84,8,"#f3f6ff")+R(40,70,120,22,8,"url(#gh)")+R(52,106,84,6,3,"#9aa8d8")+R(52,120,64,6,3,"#9aa8d8")+"</g>"+card(620,80,140,100,"".join(R(634+(i%3)*40,96+(i//3)*28,34,20,4,"url(#gh)" if i==4 else "#fff",.9 if i==4 else .12) for i in range(9)),14))
    save("svc-online-reputation-management",desk()+laptop(90,90,520,s_rev())+phone(580,140,150,p_rev(),5)+card(40,70,120,64,'<path d="M100 82l22 8v18c0 12-9 20-22 26-13-6-22-14-22-26V90z" fill="url(#g)"/>'.replace("100 82","100 82")+'<path d="M90 112l8 8 14-16" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',14))
if __name__=="__main__": build()
