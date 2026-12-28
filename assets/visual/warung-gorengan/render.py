#!/usr/bin/env python3
"""Original pixel-art warung generator for Nahelclip. No external art or footage."""
import argparse, math, subprocess
from pathlib import Path
from PIL import Image as I, ImageDraw as D
W,H=216,384
INK='#18282b'; DEEP='#16373c'; SEA='#397477'; TEAL='#589a92'; MINT='#a1c3a4'; GOLD='#ffc25a'; PALE='#ffe9a5'; CREAM='#fff0c8'; GRID='#8d4d3a'; DARKRED='#914f3d'; ORANGE='#d97742'
# Compact handmade dot-matrix lettering for the warung sign, till display and paper ticket.
letters={'A':(14,17,17,31,17,17,17),'B':(30,17,17,30,17,17,30),'C':(15,16,16,16,16,16,15),'D':(30,17,17,17,17,17,30),'E':(31,16,16,30,16,16,31),'F':(31,16,16,30,16,16,16),'G':(15,16,16,23,17,17,15),'H':(17,17,17,31,17,17,17),'I':(7,2,2,2,2,2,7),'J':(7,1,1,1,1,17,14),'K':(17,18,20,24,20,18,17),'L':(16,16,16,16,16,16,31),'M':(17,27,21,21,17,17,17),'N':(17,25,21,19,17,17,17),'O':(14,17,17,17,17,17,14),'P':(30,17,17,30,16,16,16),'Q':(14,17,17,17,21,18,13),'R':(30,17,17,30,20,18,17),'S':(15,16,16,14,1,1,30),'T':(31,4,4,4,4,4,4),'U':(17,17,17,17,17,17,14),'V':(17,17,17,17,17,10,4),'W':(17,17,17,21,21,27,17),'X':(17,17,10,4,10,17,17),'Y':(17,17,10,4,4,4,4),'Z':(31,1,2,4,8,16,31),'0':(14,17,19,21,25,17,14),'1':(4,12,4,4,4,4,14),'2':(14,17,1,2,4,8,31),'3':(30,1,1,14,1,1,30),'4':(2,6,10,18,31,2,2),'5':(31,16,16,30,1,1,30),'6':(14,16,16,30,17,17,14),'7':(31,1,2,4,4,4,4),'8':(14,17,17,14,17,17,14),'9':(14,17,17,15,1,1,14),' ':(),'-':(0,0,0,14,0,0,0),'.':(0,0,0,0,0,0,4),',':(0,0,0,0,0,4,8),':':(0,4,0,0,4,0,0),'?':(14,17,1,2,4,0,4)}
def text(d,x,y,t,s,c,center=False):
    widths=[(3 if a==' ' else (max(row.bit_length() for row in letters[a]) if letters.get(a) else 3)) for a in t]
    if center:x-=int((sum(widths)+len(t)-1)*s/2)
    for a,wi in zip(t,widths):
        for i,bits in enumerate(letters.get(a,())):
            for j in range(wi):
                if bits & (1<<(wi-j-1)):d.rectangle((x+j*s,y+i*s,x+(j+1)*s-1,y+(i+1)*s-1),fill=c)
        x+=(wi+1)*s
def r(d,b,c):d.rectangle(tuple(map(round,b)), fill=c)
def poly(d,points,c):d.polygon([(round(x),round(y)) for x,y in points],fill=c)
def l(d,points,c,w=1): d.line([(round(x),round(y)) for x,y in points],fill=c,width=w)
def avatar(role):
    # Every pixel is drawn here. Neither design depicts an actual person.
    im=I.new("RGBA",(43,47)); d=D.Draw(im)
    skin="#ca9368" if role=="seller" else "#d8aa81"
    hair="#37474e" if role=="seller" else "#55443e"
    poly(d,[(4,16),(7,9),(15,6),(29,7),(35,13),(38,22),(35,33),(27,40),(20,43),(12,38),(8,31),(4,29)], INK)
    poly(d,[(7,18),(12,12),(28,10),(33,16),(35,24),(32,32),(26,38),(20,40),(13,36),(10,29),(7,27)], skin)
    if role=="seller":
        poly(d,[(4,19),(4,13),(9,8),(23,4),(32,6),(36,12),(38,16),(31,16),(25,13),(10,17),(10,23)],hair)
        poly(d,[(3,14),(6,9),(14,4),(29,3),(37,8),(39,12),(33,13),(24,10),(12,14)], "#eee2b0")
        l(d,[(5,13),(17,9),(26,8),(35,11)], "#ce7451",2)
    else:
        poly(d,[(4,20),(3,13),(8,8),(18,5),(31,7),(36,12),(38,18),(33,21),(30,15),(20,13),(10,17),(7,24)],hair)
        poly(d,[(2,15),(6,8),(12,4),(28,3),(35,8),(36,14),(24,13),(9,17)], "#7384a7")
        poly(d,[(23,13),(35,12),(43,15),(43,17),(30,17),(22,16)], INK)
    for x in (16,27):
        r(d,(x,22,x+2,24),INK)
    l(d,[(18,31),(22,33),(27,30)],INK)
    return im
seller=avatar("seller"); buyer=avatar("buyer")
def load_head(path,h):
    # Optional local input: an already cut-out, tightly framed transparent PNG.
    im=I.open(path).convert("RGBA")
    if im.getextrema()[3][0]==255:
        raise ValueError("Gunakan PNG bertransparansi, bukan frame utuh.")
    bb=im.getchannel("A").getbbox()
    if not bb: raise ValueError("PNG kosong.")
    im=im.crop(bb)
    return im.resize((max(1,round(h*im.width/im.height)),h),I.Resampling.LANCZOS)
def head(im,s,x,y,angle):
    rr=s.rotate(angle,resample=I.Resampling.NEAREST,expand=True);im.alpha_composite(rr,(int(x-rr.width/2),int(y-rr.height/2)))
def crt(d,x,y,kind):
    # Original fried-snack sprites: two tofu triangles, bakwan, combro and a pastel.
    pts=[[(0,-5),(5,-3),(8,3),(6,5),(-6,5),(-8,3),(-5,-1)], [(-6,-3),(-3,-5),(2,-4),(5,-5),(7,-2),(7,1),(9,2),(6,5),(0,6),(-4,4),(-7,4),(-8,1)], [(-5,-4),(1,-5),(6,-3),(8,0),(7,3),(4,5),(-4,5),(-8,2),(-8,-1)]][kind%3]
    p=[(x+i,y+j) for i,j in pts];poly(d,[(i,j+2) for i,j in p],INK);poly(d,p,'#a95830');poly(d,[(x+i*.87,y+j*.78-1) for i,j in pts],['#ffc15a','#e99c45','#ecae59'][kind%3]);l(d,[(x-4,y-1),(x-2,y-3),(x+1,y-3)],'#ffe6a4');r(d,(x+2,y+1,x+4,y+2),'#c17939');d.point((x-1,y+2),fill='#8a6c3d')
def pxcoin(d,x,y):
    d.ellipse((x-7,y-7,x+7,y+7),fill=INK);d.ellipse((x-6,y-6,x+6,y+5),fill='#d79437');d.ellipse((x-4,y-5,x+4,y+3),fill=GOLD);l(d,[(x-1,y-3),(x+1,y-3),(x+1,y+1)],PALE)
def bg():
    im=I.new('RGBA',(W,H),'#83aaa0');d=D.Draw(im)
    # Late-afternoon lane, telephone wires, wall tiles and striped kiosk fabric.
    r(d,(0,0,215,22),'#456f76');r(d,(0,22,215,42),'#669995')
    for x,y in [(9,11),(49,25),(170,6),(200,18)]:
        r(d,(x,y,x+13,y+2),'#b8c9ac');r(d,(x+5,y-2,x+11,y),'#b8c9ac')
    l(d,[(-10,3),(76,16),(144,17),(221,8)],DEEP);l(d,[(9,16),(68,23),(135,23),(218,15)],'#406c6d')
    for x,h in [(0,25),(20,35),(44,29),(162,30),(196,22)]:
        r(d,(x,h,x+18,65),'#5d8783');r(d,(x+3,h+4,x+5,h+9),'#83aaa0');r(d,(x+10,h+4,x+12,h+9),'#83aaa0')
    r(d,(0,80,215,249),'#6d9a8e')
    for row in range(11):
        yy=88+row*14;r(d,(0,yy,215,yy),'#628d83')
        for xx in range((row%2)*12,216,25):r(d,(xx,yy+1,xx,yy+13),'#648f85')
    # Back shelves, canisters, jar lids.
    for x,hh in [(4,12),(14,18),(23,15),(34,11),(181,16),(191,19),(201,11),(209,17)]:
        r(d,(x,157-hh,x+6,158),'#476a65');r(d,(x+1,158-hh,x+5,155),'#98a78d');r(d,(x,155-hh,x+6,156-hh),'#486d64');r(d,(x+1,150,x+5,152),'#c7b98e')
    r(d,(0,159,215,163),'#586f61');r(d,(0,164,215,166),'#527e72')
    # Stanchions and signboard.
    for x in [4,202]:r(d,(x,48,x+7,248),DARKRED);r(d,(x+1,49,x+2,249),'#da9759')
    r(d,(11,31,205,70),INK);r(d,(13,33,202,67),'#ae633f');r(d,(16,35,200,64),DEEP);r(d,(20,37,195,38),'#4a8079')
    text(d,108,42,'GORENGAN',2,PALE,True);r(d,(22,60,195,60),'#47766f')
    # Fabric valance.
    for j in range(12):
        x=-4+j*19; col=['#c76b48','#f2d38f'][j%2];sh=['#944f3d','#bfa16b'][j%2]
        poly(d,[(x+5,69),(x+21,69),(x+20,88),(x,88)],col);poly(d,[(x,89),(x+19,89),(x+19,95),(x+16,98),(x+3,98),(x,95)],sh);r(d,(x+3,89,x+15,94),col)
    # Floor; subtle diagonal tiles and warm light.
    r(d,(0,250,215,383),'#51847e')
    for yy in [266,289,316,353]:r(d,(0,yy,215,yy+1),'#487770')
    for xx in [-200,-110,-20,70,160,250,340]:l(d,[(108+(xx-108)*.35,249),(xx,383)],'#477871',2)
    return im
background=bg()
def drawscene(n):
    t=n/30; im=background.copy();d=D.Draw(im)
    kb=int(round(math.sin(t*7)*1.1)); ka=int(round(math.sin(t*5+.9)*1.3));pay=max(0,min(1,(t-1.55)/.45)); paid=min(1,max(0,(t-1.84)/.40))
    # Original pixel bodies; optional local PNG heads are never published.
    poly(d,[(24,212),(29,182),(42,171),(62,168),(74,177),(82,191),(80,215)],INK)
    poly(d,[(26,212),(33,182),(45,173),(61,171),(72,179),(80,192),(77,215)],'#6b9373')
    poly(d,[(35,182),(45,176),(47,181),(58,181),(61,174),(70,180),(70,214),(33,214)],'#dfac64')
    poly(d,[(45,177),(49,178),(50,188),(64,185),(66,211),(42,211)],'#f6c982');r(d,(47,192,61,197),'#9c704b');r(d,(49,193,60,195),'#b78957')
    poly(d,[(132,217),(136,183),(144,174),(159,169),(173,171),(184,181),(193,209),(191,217)],INK)
    poly(d,[(133,215),(139,185),(148,178),(159,174),(174,174),(182,184),(189,211),(187,215)],'#879cc2')
    poly(d,[(147,177),(159,176),(156,184),(152,186)],'#d3d9dc');poly(d,[(159,176),(168,174),(163,187),(156,184)],'#b5c0d0')
    r(d,(161,186,161,212),'#657a9e');r(d,(176,194,183,195),'#577292')
    if seller is not None: head(im,seller,52,151+kb,-1+2*math.sin(t*5))
    if buyer is not None: head(im,buyer,159,149+ka,1-3*math.sin(t*4.7))
    # A real counter with a dark wood apron, tiled face and metal food tray.
    d=D.Draw(im)
    r(d,(0,218,215,269),INK);r(d,(0,219,215,224),'#e6b56f');r(d,(0,225,215,229),'#9f683f');r(d,(0,231,215,262),'#ae6947')
    for xx in range(-1,216,26):
        r(d,(xx,232,xx+2,263),'#955940');r(d,(xx+4,233,xx+5,260),'#c0794e')
    r(d,(0,264,215,268),'#6d4d42')
    poly(d,[(13,215),(104,212),(113,220),(107,224),(13,224),(7,221)],INK)
    poly(d,[(15,215),(102,214),(108,219),(101,221),(14,221)],'#b5beb0');r(d,(17,216,99,218),'#768a81')
    # Arms: cup tray with tongs and reach toward the packet / hand over coin.
    ex=82+round(4*math.sin(t*10)); ey=194+round(2*math.sin(t*8))
    l(d,[(70,183),(73,196),(ex,ey)],INK,7);l(d,[(71,184),(74,195),(ex,ey)],'#ce9b72',4)
    l(d,[(ex,ey),(ex+9,ey+6),(ex+10,ey+10)],'#455f60',2);l(d,[(ex+1,ey),(ex+12,ey+4),(ex+14,ey+8)],'#c7cfc0',2)
    xhand=round(145-27*pay+11*paid); yhand=round(204-13*pay+3*paid)
    l(d,[(145,187),(145,199),(xhand,yhand)],INK,8);l(d,[(145,188),(145,198),(xhand,yhand)],'#bb8465',5)
    # Warm paper pouch with zigzag rim and fried snack emblem.
    poly(d,[(151,203),(157,206),(161,203),(165,206),(170,202),(175,205),(181,203),(179,224),(155,224)],INK)
    poly(d,[(153,206),(157,208),(161,206),(165,208),(170,206),(175,208),(179,206),(177,222),(157,222)],'#daa663')
    r(d,(158,211,176,212),'#f4c983');l(d,[(161,218),(164,215),(169,215),(171,218),(161,218)],'#9f663c')
    # Five individual snacks move from seller's tray to the buyer's packet.
    count=0
    for i in range(5):
        start=.32+i*.20; p=max(0,min(1,(t-start)/.46));x0=22+i*17;y0=214+([1,-1,0,1,-1][i])
        if p>=1:count+=1;continue
        xx=x0+(165-x0)*p; yy=y0-3*p-33*math.sin(math.pi*p)
        crt(d,round(xx),round(yy),i)
    # Register display updates as the newly drawn receipt comes out; clean, wide read.
    r(d,(22,235,193,259),INK);r(d,(24,237,191,257),'#2b5350');r(d,(28,240,29,241),'#9cc098')
    text(d,108,244,'DIAMBIL  '+str(count)+'  PCS',1,PALE,True)
    if t>=1.56:
        pc=min(1,(t-1.56)/.35); x=round(145-53*pc); y=round(196-18*math.sin(math.pi*pc))
        if t<2.05:pxcoin(d,x,y)
    # Final receipt from the till; no brand panels or fake pricing.
    if t>=1.67:
        p=min(1,(t-1.67)/.32);v=1-(1-p)**3;yo=int(221-28*v)
        poly(d,[(70,yo),(139,yo),(139,yo+18),(136,yo+20),(133,yo+18),(130,yo+20),(126,yo+18),(123,yo+20),(119,yo+18),(116,yo+20),(112,yo+18),(109,yo+20),(105,yo+18),(102,yo+20),(98,yo+18),(95,yo+20),(91,yo+18),(88,yo+20),(84,yo+18),(81,yo+20),(78,yo+18),(74,yo+20),(70,yo+18)],INK)
        r(d,(72,yo+1,137,yo+17),CREAM);text(d,105,yo+6,'BAYAR 1',1,INK,True)
        if 1.92<t<2.18:
            for dx,dy in [(-3,-4),(72,-2),(69,-7)]:l(d,[(70+dx,yo+dy),(68+dx,yo+dy-2)],PALE)
    return im.convert("RGB")

def main():
    global seller,buyer
    ap=argparse.ArgumentParser(description="Animasi warung gorengan pixel (93 frame / 30 fps).")
    ap.add_argument("output",type=Path,help="MP4 9:16, atau PNG untuk satu frame.")
    ap.add_argument("--width",type=int,default=432,choices=[216,432,648,864,1080])
    ap.add_argument("--frame",type=int,default=75,choices=range(93),metavar="0..92",help="Frame untuk PNG.")
    ap.add_argument("--headless",action="store_true",help="Hapus kedua kepala untuk compositing manual.")
    ap.add_argument("--buyer",type=Path,help="PNG transparan opsional; gunakan hanya dengan izin.")
    ap.add_argument("--seller",type=Path,help="PNG transparan opsional; gunakan hanya dengan izin.")
    args=ap.parse_args()
    if args.headless: seller=buyer=None
    if args.seller: seller=load_head(args.seller,57)
    if args.buyer: buyer=load_head(args.buyer,62)
    size=(args.width,args.width*16//9)
    if args.output.suffix.lower()==".png":
        drawscene(args.frame).resize(size,I.Resampling.NEAREST).save(args.output); return
    if args.output.suffix.lower()!=".mp4": ap.error("Gunakan ekstensi .mp4 atau .png")
    ff=["ffmpeg","-y","-hide_banner","-loglevel","error","-f","rawvideo","-s","216x384","-pix_fmt","rgb24","-r","30","-i","-","-vf",f"scale={size[0]}:{size[1]}:flags=neighbor","-c:v","libx264","-preset","fast","-crf","17","-threads","2","-pix_fmt","yuv420p","-an","-movflags","+faststart",str(args.output)]
    p=subprocess.Popen(ff,stdin=subprocess.PIPE)
    try:
        for n in range(93): p.stdin.write(drawscene(n).tobytes())
    finally:
        p.stdin.close(); rc=p.wait()
    if rc: raise SystemExit(rc)
if __name__=="__main__": main()
