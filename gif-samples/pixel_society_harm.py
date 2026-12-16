"""Individual, non-graphic illustrations of dangerous objects and harmful events. Pending review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bomb(f,n):
    c=Canvas();t=f/n
    # A conventional fictional bomb pictogram, not a realistic device or construction diagram.
    poly(c,[(38+round(22*cos(a*pi/36)),47+round(22*sin(a*pi/36))) for a in range(72)],'D');poly(c,[(38+round(17*cos(a*pi/36)),49+round(17*sin(a*pi/36))) for a in range(72)],'K');c.rect(23,33,7,9,'N');c.rect(34,21,10,7,'D');line(c,[(39,21),(43,13),(51,12),(55,17)],'T',3)
    r=4+round(2*sin(t*4*pi));line(c,[(55-r,17),(55+r,17)],'Y',2);line(c,[(55,17-r),(55,17+r)],'O',2);c.outline();return c


def frame_explode(f,n):
    c=Canvas();t=f/n
    # A balloon bursts, illustrating the verb through a familiar nonviolent event.
    u=t*1.35
    if u<.55:
        r=20+round(7*u/.55);poly(c,[(40+round(r*cos(a*pi/36)),35+round((r+5)*sin(a*pi/36))) for a in range(72)],'R');c.rect(26,21,5,10,'M');poly(c,[(37,61),(43,61),(45,66),(35,66)],'r');line(c,[(40,66),(42,71),(39,75)],'T',1)
    else:
        q=min(1,(u-.55)/.45)
        for i in range(8):
            a=i*pi/4;r=9+round(23*q);x=40+round(r*cos(a));y=37+round(r*sin(a));poly(c,[(x-3,y-2),(x+3,y-3),(x+2,y+3)],'R')
        if q<.55:line(c,[(30,37),(50,37)],'Y',3);line(c,[(40,27),(40,47)],'Y',3)
    c.outline();return c


def frame_explosion(f,n):
    c=Canvas();t=f/n
    # An abstract expanding burst and cloud, with no identifiable explosive mechanism.
    u=min(1,t*1.35);r=12+round(21*u);pts=[]
    for i in range(24):
        a=i*pi/12;rr=r if i%2==0 else r*.55;pts.append((40+round(rr*cos(a)),39+round(rr*sin(a))))
    poly(c,pts,'O');poly(c,[(40+round((r*.55)*cos(a*pi/18)),39+round((r*.55)*sin(a*pi/18))) for a in range(36)],'Y')
    for i in range(3):
        x=24+i*16;y=59+round(5*u);poly(c,[(x-9,y),(x-7,y-7),(x+5,y-9),(x+10,y-3),(x+7,y+6),(x-6,y+6)],'N')
    c.outline();return c


def frame_gun(f,n):
    c=Canvas();t=f/n
    # A simplified side-view firearm vocabulary pictogram, not a technical rendering.
    poly(c,[(12,23),(67,23),(67,37),(40,37),(33,68),(17,68),(23,37),(12,37)],'D');c.rect(14,26,50,5,'N');poly(c,[(25,41),(34,41),(29,64),(21,64)],'K');line(c,[(39,39),(48,39),(48,50),(36,50)],'D',3)
    d=round(2*sin(t*2*pi));line(c,[(9,19+d),(9,14+d),(17,14+d)],'Y',2);line(c,[(63,14+d),(71,14+d),(71,19+d)],'Y',2);c.outline();return c


def frame_shoot(f,n):
    c=Canvas();t=f/n
    # A fictional arcade-style target changes from intact to marked; no person is targeted.
    poly(c,[(14,32),(41,32),(41,40),(29,40),(24,56),(13,56),(18,40),(14,40)],'D');c.rect(15,34,24,3,'N');c.rect(59,12,4,58,'T');c.rect(50,22,22,31,'W');c.rect(53,26,16,23,'R');c.rect(57,30,8,15,'W');c.rect(59,35,4,5,'R')
    if .25<t<.45:poly(c,[(43,32),(48,35),(53,30),(51,38),(53,44),(47,40),(43,43)],'Y')
    if t>=.45:c.rect(59,35,4,5,'D')
    c.outline();return c


def frame_weapon(f,n):
    c=Canvas();t=f/n
    # A sword and simplified firearm are displayed as examples of the object category.
    poly(c,[(9,9),(20,13),(42,45),(35,52),(13,23)],'N');line(c,[(15,15),(36,43)],'W',2);line(c,[(26,48),(42,36)],'Y',5);line(c,[(37,47),(47,61)],'H',6);c.rect(44,59,9,7,'Y');poly(c,[(43,13),(72,13),(72,26),(58,26),(54,43),(44,43),(49,26),(43,26)],'D');c.rect(45,16,24,4,'N');d=round(2*sin(t*2*pi));line(c,[(7+d,66),(7+d,73),(72-d,73),(72-d,66)],'O',2);c.outline();return c


def frame_kill(f,n):
    c=Canvas();t=f/n
    # A fictional plant is destroyed, then wilts; this illustrates causing death without bodily violence.
    c.rect(23,55,34,8,'T');poly(c,[(27,63),(53,63),(48,73),(32,73)],'H');u=min(1,t*1.35);d=round(12*u);col='G' if u<.55 else 'T';line(c,[(40,55),(40+d,36+d),(40+d,18+d)],col,3);poly(c,[(40+d,30+d),(26+d,19+d),(25+d,30+d),(40+d,39+d)],col);poly(c,[(40+d,24+d),(53+d,13+d),(59+d,21+d),(40+d,33+d)],col);c.rect(8,8,19,15,'D');c.rect(11,5,13,5,'N');line(c,[(28,17),(35,23),(38,27)],'N',2);c.outline();return c


def frame_killing(f,n):
    c=Canvas();t=f/n
    # A solemn memorial represents loss of multiple lives without showing an act of violence.
    c.rect(6,7,68,66,'L');c.rect(10,65,60,8,'T');
    for x in (18,40,62):
        c.rect(x-7,29,14,24,'N');c.rect(x-5,25,10,5,'N');c.rect(x-4,38,8,2,'D');c.rect(x-5,46,10,2,'D');c.rect(x-3,56,6,9,'W');d=round(2*sin(t*2*pi+x));poly(c,[(x,48+d),(x-3,53),(x,56),(x+3,53)],'Y')
    c.outline();return c


def frame_murder(f,n):
    c=Canvas();t=f/n
    # A fictional homicide investigation, represented through a memorial portrait and case folder.
    c.rect(8,9,31,40,'H');c.rect(12,13,23,32,'W');c.rect(19,18,11,12,'S');c.rect(19,18,11,4,'H');c.rect(16,30,17,13,'B');poly(c,[(10,46),(10,40),(34,13),(38,13),(38,19),(15,46)],'K');c.rect(44,22,28,44,'T');c.rect(48,27,20,34,'W');c.rect(51,32,14,3,'N');c.rect(51,39,12,2,'N');c.rect(51,45,14,2,'N');d=round(4*sin(t*2*pi));pts=[(57+round(9*cos(a*pi/12)),47+d+round(9*sin(a*pi/12))) for a in range(25)];line(c,pts,'D',3);line(c,[(64,54+d),(72,62+d)],'D',4);c.outline();return c

SOCIETY_HARM={
 'bomb':(frame_bomb,'A conventional fictional bomb pictogram.'),
 'explode':(frame_explode,'A balloon expands and bursts.'),
 'explosion':(frame_explosion,'An abstract expanding explosion and smoke cloud.'),
 'gun':(frame_gun,'A simplified firearm pictogram.'),
 'shoot':(frame_shoot,'A fictional target-shooting illustration without a human target.'),
 'weapon':(frame_weapon,'A sword and firearm represent examples of weapons.'),
 'kill':(frame_kill,'A plant is caused to die; the illustration is non-graphic.'),
 'killing':(frame_killing,'A memorial represents the loss of multiple lives.'),
 'murder':(frame_murder,'A memorial portrait and investigative case folder represent a fictional homicide investigation.'),
}
