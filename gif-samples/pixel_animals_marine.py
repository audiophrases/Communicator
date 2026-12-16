"""Individually drawn marine animals, with distinct silhouettes and characteristic locomotion. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_dolphin(f,n):
    c=Canvas();t=f/n
    c.rect(5,55,70,19,'C');d=round(4*sin(t*2*pi));poly(c,[(13,43+d),(24,26),(40,18),(55,20),(64,26),(73,30),(74,34),(61,35),(53,44),(39,50),(24,49)],'N');poly(c,[(20,43+d),(38,42),(54,32),(62,35),(52,45),(38,50),(24,49)],'W');poly(c,[(32,23),(34,9),(43,14),(46,20)],'n');poly(c,[(39,40),(45,42),(34,57),(29,52)],'n');poly(c,[(16,39+d),(5,30+d),(5,39+d),(12,47+d),(5,55+d),(10,59+d),(23,47+d)],'N');c.rect(59,26,4,4,'K');line(c,[(61,33),(72,33)],'D',1)
    for i,x in enumerate((16,38,61)):c.rect(x,60+int((t*10+i*3)%10),10,2,'W')
    c.outline();return c


def frame_whale(f,n):
    c=Canvas();t=f/n
    c.rect(5,51,70,23,'C');d=round(3*sin(t*2*pi));poly(c,[(12,36),(21,24),(39,20),(59,23),(70,31),(74,43),(68,53),(51,59),(26,56),(12,48)],'B');poly(c,[(30,48),(50,49),(70,43),(68,53),(51,59),(33,56)],'W');line(c,[(49,50),(51,56)],'N',1);line(c,[(56,49),(59,54)],'N',1);line(c,[(62,47),(65,51)],'N',1);poly(c,[(16,37),(7,28+d),(4,16+d),(13,20+d),(19,29+d),(26,17+d),(33,16+d),(29,27+d),(20,38)],'B');poly(c,[(38,46),(45,49),(33,63),(26,59)],'b');c.rect(64,34,4,4,'K');c.rect(47,20,6,3,'b')
    for i in range(5):
        u=(t*1.6+i*.16)%1;x=50+round((i-2)*5*u);y=19-round(15*u);c.rect(x,y,3,4,'C')
    c.outline();return c


def frame_shark(f,n):
    c=Canvas();t=f/n
    # Pointed snout, upright triangular dorsal fin, visible gills and asymmetric tail.
    d=round(4*sin(t*2*pi));poly(c,[(14,34),(31,25),(48,24),(65,30),(76,39),(66,47),(47,51),(28,47),(14,43)],'N');poly(c,[(15,42),(32,41),(50,40),(76,39),(66,47),(47,51),(28,47)],'W');poly(c,[(33,27),(44,7),(47,26)],'n');poly(c,[(37,40),(48,44),(34,63),(29,57)],'n');poly(c,[(15,35),(7,15+d),(4,27+d),(10,40),(4,58+d),(11,54+d),(19,43)],'N');c.rect(62,33,5,4,'K');line(c,[(65,43),(73,40)],'D',2)
    for x in (48,52,56):line(c,[(x,34),(x-2,41)],'D',1)
    c.outline();return c


def frame_octopus(f,n):
    c=Canvas();t=f/n
    # Eight separate arms curl and extend around a rounded mantle.
    for i in range(8):
        a=(i-3.5)*.24;bx=40+round((i-3.5)*5);ex=40+round((i-3.5)*9);d=round(4*sin(t*2*pi+i*.7));pts=[(bx,40),(bx+round(8*a),51),(ex,61+d),(ex+round(5*a),70+d//2),(ex-round(4*a),73+d//2)];line(c,pts,'P' if i%2==0 else 'p',6);c.rect(ex-1,61+d,3,3,'M')
    poly(c,[(23,14),(32,7),(48,7),(58,17),(62,32),(55,45),(45,51),(34,51),(23,44),(18,31)],'P');poly(c,[(25,17),(33,11),(45,11),(49,16),(35,18),(29,28),(23,27)],'M');c.rect(28,30,7,7,'W');c.rect(46,30,7,7,'W');c.rect(31,32,4,5,'K');c.rect(46,32,4,5,'K');line(c,[(36,41),(40,44),(44,41)],'p',2);c.outline();return c


def frame_jellyfish(f,n):
    c=Canvas();t=f/n
    d=round(3*sin(t*2*pi));poly(c,[(13,34+d),(16,22+d),(25,12+d),(40,8+d),(55,12+d),(64,22+d),(67,34+d),(59,42+d),(49,39+d),(40,44+d),(31,39+d),(21,42+d)],'M');poly(c,[(20,31+d),(24,23+d),(32,16+d),(40,13+d),(43,17+d),(32,21+d),(27,31+d)],'L');line(c,[(20,35+d),(32,38+d),(48,38+d),(60,35+d)],'m',2)
    for i,x in enumerate((22,30,39,48,57)):
        pts=[(x+round(3*sin(t*2*pi+j*.6+i)),40+d+j*5) for j in range(7)];line(c,pts,'P' if i%2 else 'M',3)
    c.outline();return c


def frame_crab(f,n):
    c=Canvas();t=f/n
    d=round(3*sin(t*4*pi));
    for side in (-1,1):
        for i in range(4):
            x=40+side*(15+i%2*4);y=47+i*3;line(c,[(x,y),(40+side*(23+i*3),y+5+d*(-1 if i%2 else 1)),(40+side*(25+i*3),y+10)],'r',3)
    poly(c,[(19,34),(30,28),(50,28),(61,34),(66,45),(58,56),(22,56),(14,45)],'R');poly(c,[(25,35),(36,31),(48,31),(55,37),(48,42),(30,42)],'O');line(c,[(30,31),(28,20)],'R',5);line(c,[(50,31),(52,20)],'R',5);c.rect(24,16,8,7,'K');c.rect(48,16,8,7,'K');c.rect(25,17,3,3,'W');c.rect(49,17,3,3,'W');line(c,[(20,40),(12,30),(12,21+d)],'R',6);line(c,[(60,40),(68,30),(68,21-d)],'R',6)
    for x,dy in ((12,d),(68,-d)):poly(c,[(x-8,20+dy),(x-9,11+dy),(x-3,5+dy),(x,14+dy),(x+5,7+dy),(x+9,13+dy),(x+8,21+dy),(x,26+dy)],'R')
    c.outline();return c


def frame_turtle(f,n):
    c=Canvas();t=f/n
    # A domed, patterned shell and four short legs distinguish a land turtle.
    d=round(3*sin(t*4*pi));poly(c,[(12,48),(19,37),(35,24),(49,24),(60,35),(64,48),(57,58),(21,58)],'G');poly(c,[(19,43),(30,29),(43,27),(55,34),(59,46),(48,53),(28,53)],'g');line(c,[(31,30),(34,42),(26,52)],'Y',2);line(c,[(43,28),(45,40),(56,48)],'Y',2);line(c,[(34,42),(45,40),(48,53)],'Y',2);poly(c,[(12,48),(5,51),(13,55)],'G');poly(c,[(57,43),(65,33),(73,34),(76,41),(73,48),(62,50)],'G');c.rect(69,37,4,4,'K');line(c,[(69,45),(75,43)],'g',1)
    for x,dd in ((21,d),(33,-d),(47,-d),(57,d)):poly(c,[(x,53),(x+6,53),(x+8+dd,65),(x+3+dd,69),(x-3+dd,66)],'G')
    c.outline();return c


def frame_shell(f,n):
    c=Canvas();t=f/n
    # A fan-shaped scallop shell opens slightly, showing its hinged interior.
    c.rect(5,68,70,6,'T');d=round(3*sin(t*2*pi));poly(c,[(40,62),(17,48),(8,28),(15,15),(28,8),(40,5),(52,8),(65,15),(72,28),(63,48)],'M');poly(c,[(40,57),(22,45),(14,28),(22,19),(31,14),(40,11),(49,14),(58,19),(66,28),(58,45)],'L');
    for x,y in ((16,27),(25,18),(40,12),(55,18),(64,27)):line(c,[(40,58),(x,y)],'m',2)
    poly(c,[(40,62),(19,53+d),(12,45+d),(27,50+d),(40,53+d),(53,50+d),(68,45+d),(61,53+d)],'M');c.rect(35,58,10,7,'T');c.outline();return c

ANIMALS_MARINE={
 'dolphin':(frame_dolphin,'A dolphin with a curved body, beak-like snout and horizontal tail swims above rippling water.'),
 'whale':(frame_whale,'A large blue whale with a horizontal tail fluke and a visible blowhole spout.'),
 'shark':(frame_shark,'A streamlined shark with a triangular dorsal fin, pointed snout and visible gills.'),
 'octopus':(frame_octopus,'A rounded octopus mantle above eight separately animated curling arms.'),
 'jellyfish':(frame_jellyfish,'A translucent-coloured jellyfish bell pulses while trailing tentacles undulate.'),
 'crab':(frame_crab,'A red crab with two moving pincers, stalked eyes and jointed walking legs.'),
 'turtle':(frame_turtle,'A land turtle with a patterned domed shell and short moving legs.'),
 'shell':(frame_shell,'A ribbed scallop shell with a small movement at its hinge.'),
}
