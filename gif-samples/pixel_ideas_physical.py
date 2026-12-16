"""Individually authored physical phenomena and material concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_force(f,n):
    c=Canvas();t=f/n
    # A hand applies force to a spring, compressing it against a fixed support.
    c.rect(66,12,8,60,'D');c.rect(8,62,66,8,'N');u=min(1,t*1.35);x=18+round(22*u);pts=[(x,39)]
    for i in range(13):pts.append((x+round((63-x)*i/12),28 if i%2==0 else 50))
    pts.append((64,39));line(c,pts,'B',3);c.rect(x-4,25,5,28,'N');poly(c,[(5,30),(x-4,30),(x-4,47),(5,47)],'S');line(c,[(8,17),(x,17)],'O',3);poly(c,[(x-5,12),(x+3,17),(x-5,22)],'O');c.outline();return c


def frame_strength(f,n):
    c=Canvas();t=f/n
    # A person raises a substantial weight using muscular strength.
    c.rect(28,27,24,21,'E');c.rect(28,27,24,6,'h');c.rect(34,37,3,3,'D');c.rect(44,37,3,3,'D');c.rect(25,48,30,16,'G');c.rect(28,64,10,9,'D');c.rect(43,64,10,9,'D');d=round(8*sin(t*pi));y=18-d;line(c,[(26,51),(19,39),(19,y+3)],'E',6);line(c,[(54,51),(61,39),(61,y+3)],'E',6);c.rect(10,y,60,4,'N');c.rect(7,y-6,9,16,'D');c.rect(64,y-6,9,16,'D');c.rect(17,y-3,5,10,'D');c.rect(58,y-3,5,10,'D');c.outline();return c


def frame_pressure(f,n):
    c=Canvas();t=f/n
    # A weight compresses a soft pad against a firm surface.
    c.rect(7,64,66,9,'T');d=round(9*sin(t*pi));poly(c,[(18-d,43+d),(62+d,43+d),(67+d//2,63),(13-d//2,63)],'C');c.rect(20,20+d,40,23,'D');c.rect(23,23+d,34,4,'N');line(c,[(40,6),(40,16+d)],'O',3);poly(c,[(34,12+d),(46,12+d),(40,19+d)],'O');c.outline();return c


def frame_balance(f,n):
    c=Canvas();t=f/n
    # Equal loads bring a balance scale to a level position.
    c.rect(37,20,6,46,'T');c.rect(22,66,36,7,'H');u=min(1,t*1.35);d=round(10*(1-u));line(c,[(14,26+d),(66,26-d)],'Y',4)
    for x,s in ((16,1),(64,-1)):
        y=49+d*s;line(c,[(x,26+d*s),(x-9,y),(x+9,y),(x,26+d*s)],'N',1);poly(c,[(x-10,y),(x+10,y),(x+6,y+5),(x-6,y+5)],'Y');c.rect(x-5,y-10,10,10,'B')
    c.outline();return c


def frame_movement(f,n):
    c=Canvas();t=f/n
    # A rolling ball changes its physical position along a curved path.
    pts=[(12,60),(19,45),(29,32),(43,24),(58,29),(69,43)];line(c,pts,'N',1);u=min(1,t*1.35);k=min(4,int(u*5));q=min(1,u*5-k);a,b=pts[k],pts[k+1];x=round(a[0]+(b[0]-a[0])*q);y=round(a[1]+(b[1]-a[1])*q);poly(c,[(x+round(9*cos(a*pi/12)),y+round(9*sin(a*pi/12))) for a in range(24)],'R');a=t*6*pi;line(c,[(x,y),(x+round(7*cos(a)),y+round(7*sin(a)))],'W',2);line(c,[(11,69),(69,69)],'T',3);c.outline();return c


def frame_impact(f,n):
    c=Canvas();t=f/n
    # A falling ball strikes the surface of a soft pad, producing a visible deformation.
    c.rect(7,67,66,6,'T');u=min(1,t*1.35);d=round(7*max(0,1-abs(u-.72)*5));poly(c,[(14-d//2,54+d),(66+d//2,54+d),(66+d//2,67),(14-d//2,67)],'G');y=14+round(34*min(1,u/.72))-round(12*max(0,(u-.72)/.28));poly(c,[(40+round(10*cos(a*pi/12)),y+round(10*sin(a*pi/12))) for a in range(24)],'B')
    if .59<u<.85:
        line(c,[(25,51),(17,42)],'O',3);line(c,[(55,51),(63,42)],'O',3);line(c,[(21,58),(12,57)],'O',2);line(c,[(59,58),(68,57)],'O',2)
    c.outline();return c


def frame_growth(f,n):
    c=Canvas();t=f/n
    # A seedling develops visibly taller stems and additional leaves.
    c.rect(19,60,42,8,'T');poly(c,[(24,68),(56,68),(53,74),(27,74)],'H');u=min(1,t*1.35);h=12+round(39*u);line(c,[(40,60),(40,60-h)],'g',4)
    for i in range(1,1+min(4,int(u*4)+1)):
        y=60-round(h*i/(min(4,int(u*4)+1)+1));s=-1 if i%2 else 1;poly(c,[(40,y),(40+s*11,y-9),(40+s*15,y-4),(40+s*11,y+3),(40,y+3)],'G')
    poly(c,[(40,60-h),(35,53-h),(40,48-h if h<44 else 5),(45,53-h),(40,60-h)],'G');c.outline();return c


def frame_noise(f,n):
    c=Canvas();t=f/n
    # A loudspeaker emits irregular sound waves of changing amplitude.
    poly(c,[(7,29),(20,29),(38,15),(38,65),(20,51),(7,51)],'D');c.rect(10,32,8,16,'N');line(c,[(34,22),(34,58)],'N',2)
    for i in range(3):
        x=44+i*9;a=round(4*sin(t*4*pi-i));line(c,[(x,24-a-i*3),(x+5,31),(x+1,39),(x+6,47),(x,56+a+i*3)],'O' if i==1 else 'Y',3)
    c.outline();return c

IDEAS_PHYSICAL={
 'force':(frame_force,'An applied force compresses a spring.'),
 'strength':(frame_strength,'A person raises a substantial weight using muscular strength.'),
 'pressure':(frame_pressure,'A weight presses against a deformable pad.'),
 'balance':(frame_balance,'Two loads reach a level balance.'),
 'movement':(frame_movement,'A rolling ball changes position along a path.'),
 'impact':(frame_impact,'A falling ball strikes and deforms a soft pad.'),
 'growth':(frame_growth,'A seedling gains height and leaves.'),
 'noise':(frame_noise,'Irregular sound waves emerge from a loudspeaker.'),
}
