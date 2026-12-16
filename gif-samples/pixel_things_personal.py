"""Individually drawn personal and household objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_toothbrush(f,n):
    c=Canvas();t=f/n
    # A long toothbrush handle terminates in a recognizable rectangular bristle head.
    poly(c,[(9,65),(14,72),(23,71),(53,30),(58,24),(52,19),(45,27)],'B');line(c,[(16,65),(37,40)],'C',4)
    poly(c,[(47,23),(59,8),(70,15),(58,31)],'B')
    for i in range(5):
        x=50+i*3;y=23-i*4;line(c,[(x,y),(x+8,y+5)],'N',3);line(c,[(x+4,y+2),(x+8,y+5)],'W',2)
    d=round(2*sin(t*2*pi));poly(c,[(58,28+d),(63,25+d),(67,18+d),(72,20+d),(69,29+d),(64,34+d)],'G');line(c,[(61,29+d),(68,23+d)],'W',2);c.outline();return c


def frame_soap(f,n):
    c=Canvas();t=f/n
    # A rounded bar of soap sits in a small dish with drifting bubbles.
    poly(c,[(7,49),(15,40),(65,40),(73,49),(69,63),(11,63)],'N');poly(c,[(12,49),(68,49),(65,58),(15,58)],'C')
    poly(c,[(17,31),(25,23),(58,23),(65,31),(65,47),(57,54),(25,54),(17,47)],'M');poly(c,[(17,43),(25,50),(57,50),(65,43),(65,47),(57,54),(25,54),(17,47)],'m');c.rect(29,29,25,4,'L')
    for i,(x,y,r) in enumerate(((15,18,6),(39,10,5),(65,14,7))):
        d=round(3*sin(t*2*pi+i));line(c,[(x+round(r*cos(a*pi/12)),y+d+round(r*sin(a*pi/12))) for a in range(25)],'C',2);c.rect(x-2,y+d-3,3,2,'W')
    c.outline();return c


def frame_towel(f,n):
    c=Canvas();t=f/n
    # An absorbent hand towel hangs folded over a bathroom rail.
    c.rect(6,14,68,6,'D');c.rect(6,11,7,12,'N');c.rect(67,11,7,12,'N');d=round(2*sin(t*2*pi));poly(c,[(17,16),(62,16),(62+d,66),(18+d,66)],'C');poly(c,[(17,16),(27,16),(27+d,66),(18+d,66)],'c');c.rect(29,19,29,4,'W');c.rect(29+d,51,29,5,'B');c.rect(29+d,60,29,3,'B')
    for x in range(20,63,5):c.rect(x+d,66,2,6,'C')
    c.outline();return c


def frame_bin(f,n):
    c=Canvas();t=f/n
    # A pedal rubbish bin has a hinged lid and a visible discarded paper ball.
    poly(c,[(20,27),(60,27),(56,68),(24,68)],'N');poly(c,[(25,31),(55,31),(52,64),(28,64)],'W');c.rect(26,35,5,26,'L');c.rect(18,68,44,5,'D');c.rect(35,72,12,4,'D')
    d=round(13*sin(t*pi));poly(c,[(17,23),(61,23-d),(65,29-d),(17,29)],'D');c.rect(17,25,8,4,'N')
    if .2<t<.7:
        y=5+round((t-.2)*38);poly(c,[(42,y),(47,y-3),(53,y),(55,y+6),(49,y+10),(43,y+8)],'L');line(c,[(46,y),(49,y+5),(53,y+2)],'N',1)
    c.outline();return c


def frame_bag(f,n):
    c=Canvas();t=f/n
    # A reusable shopping bag with loop handles, open top and fabric folds.
    line(c,[(23,29),(23,14),(29,7),(36,7),(41,14),(41,29)],'H',5);line(c,[(40,29),(40,14),(46,7),(53,7),(59,14),(59,29)],'T',5)
    d=round(2*sin(t*2*pi));poly(c,[(12,28),(65,28),(69+d,70),(10+d,70)],'T');poly(c,[(12,28),(65,28),(61,34),(17,34)],'H');poly(c,[(59,34),(65,28),(69+d,70),(57+d,70)],'H');line(c,[(18,37),(16+d,64)],'L',3);line(c,[(26,43),(24+d,64)],'L',1);c.outline();return c


def frame_box(f,n):
    c=Canvas();t=f/n
    # An empty cardboard box is shown in three-quarter view with open flaps.
    poly(c,[(12,29),(40,17),(68,29),(68,62),(40,75),(12,62)],'T');poly(c,[(12,29),(40,42),(40,75),(12,62)],'L');poly(c,[(40,42),(68,29),(68,62),(40,75)],'H');poly(c,[(12,29),(40,17),(68,29),(40,42)],'D')
    d=round(3*sin(t*2*pi));poly(c,[(12,29),(5,15+d),(31,5+d),(40,17)],'T');poly(c,[(40,17),(50,5+d),(75,15+d),(68,29)],'L');poly(c,[(12,29),(40,42),(32,49+d),(5,37+d)],'T');poly(c,[(40,42),(68,29),(75,37+d),(49,49+d)],'L');c.outline();return c


def frame_umbrella(f,n):
    c=Canvas();t=f/n
    # A curved rain umbrella shelters the space below its canopy.
    line(c,[(40,11),(40,65),(44,72),(50,72),(54,66)],'D',4);poly(c,[(5,40),(9,28),(19,17),(32,11),(48,11),(61,17),(71,28),(75,40),(64,36),(52,40),(40,36),(28,40),(16,36)],'R');poly(c,[(40,11),(49,17),(57,28),(64,36),(52,40),(40,36)],'M');poly(c,[(32,11),(25,18),(20,28),(16,36),(28,40),(40,36),(40,11)],'r')
    for i,x in enumerate((8,18,59,71)):
        y=3+int((t*18+i*5)%13);line(c,[(x,y),(x-2,y+5)],'B',2)
    c.outline();return c


def frame_toy(f,n):
    c=Canvas();t=f/n
    # A brightly painted wooden pull-along toy duck with rotating wheels.
    poly(c,[(11,41),(20,36),(30,40),(44,40),(45,28),(52,18),(63,18),(70,27),(68,39),(62,48),(50,58),(22,58),(12,51)],'Y');poly(c,[(67,27),(76,31),(68,35)],'O');c.rect(60,25,4,4,'K');poly(c,[(24,43),(40,40),(47,47),(38,54),(26,51)],'O');c.rect(15,57,48,7,'R')
    for x in (25,55):
        y=67;r=8;poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'B');a=t*2*pi;line(c,[(x-round(5*cos(a)),y-round(5*sin(a))),(x+round(5*cos(a)),y+round(5*sin(a)))],'W',2)
    line(c,[(15,59),(7,64),(3,72)],'H',2);c.outline();return c

THINGS_PERSONAL={
 'toothbrush':(frame_toothbrush,'A toothbrush has a long handle, distinct bristles and a small amount of toothpaste.'),
 'soap':(frame_soap,'A rounded bar of soap sits in a dish with drifting bubbles.'),
 'towel':(frame_towel,'An absorbent fabric towel hangs folded over a bathroom rail.'),
 'bin':(frame_bin,'A pedal rubbish bin opens to receive discarded paper.'),
 'bag':(frame_bag,'A reusable fabric shopping bag has loop handles and an open top.'),
 'box':(frame_box,'An empty cardboard box has four open flaps.'),
 'umbrella':(frame_umbrella,'A curved umbrella canopy protects the space below from falling rain.'),
 'toy':(frame_toy,'A painted wooden pull-along toy duck has turning wheels.'),
}
