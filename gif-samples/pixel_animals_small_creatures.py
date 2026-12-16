"""Individually drawn insects, arachnids and other small creatures. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ant(f,n):
    c=Canvas();t=f/n
    # Three clearly segmented body regions, six jointed legs and elbowed antennae.
    d=round(4*sin(t*4*pi))
    for i,x in enumerate((32,40,47)):
        q=d if i%2==0 else -d
        line(c,[(x,37),(x-8,23+q),(x-16,15+q)],'H',3)
        line(c,[(x,43),(x-5,57-q),(x-13,66-q)],'H',3)
    poly(c,[(8,31),(15,24),(27,25),(34,33),(34,45),(26,53),(14,52),(7,44)],'r');poly(c,[(31,34),(39,29),(47,34),(49,43),(41,49),(33,45)],'R');poly(c,[(47,30),(57,26),(66,31),(70,40),(65,49),(55,51),(47,44)],'r');c.rect(57,32,5,4,'O');c.rect(63,35,3,4,'K');line(c,[(60,29),(63,17),(72,11+d)],'H',2);line(c,[(67,32),(74,25),(75,17-d)],'H',2);line(c,[(67,42),(74,45),(69,49)],'H',2);c.rect(14,29,9,4,'R');c.outline();return c


def frame_bee(f,n):
    c=Canvas();t=f/n
    # Fuzzy striped abdomen and rapidly moving paired wings.
    d=round(7*sin(t*6*pi));poly(c,[(35,30),(25,12+d),(30,5+d//2),(43,12+d),(46,30)],'C');poly(c,[(44,30),(48,11-d),(58,6-d//2),(63,15-d),(54,34)],'W');poly(c,[(9,39),(19,29),(34,29),(47,39),(43,54),(29,63),(16,57)],'Y');poly(c,[(15,33),(21,30),(27,60),(20,58)],'D');poly(c,[(31,29),(37,31),(41,55),(34,60)],'D');poly(c,[(8,42),(4,46),(12,48)],'D');poly(c,[(44,30),(56,25),(67,32),(70,43),(63,53),(51,54),(43,46)],'Y');c.rect(59,34,5,6,'K');line(c,[(51,28),(48,18),(43,15)],'H',2);line(c,[(62,28),(67,18),(72,17)],'H',2)
    for x in (24,35,48):line(c,[(x,53),(x-3,62),(x+3,68)],'H',2)
    c.outline();return c


def frame_butterfly(f,n):
    c=Canvas();t=f/n
    # Symmetrical patterned wings open and close around a narrow body.
    w=round(12+15*abs(cos(t*4*pi)))
    for s in (-1,1):
        x=lambda a:40+s*round(a*w/27)
        poly(c,[(40,32),(x(18),9),(x(30),12),(x(33),25),(x(26),39),(40,47)],'P');poly(c,[(40,42),(x(24),40),(x(29),54),(x(23),68),(x(12),70),(40,55)],'M');poly(c,[(x(7),30),(x(20),16),(x(26),22),(x(22),32),(x(13),38)],'Y');poly(c,[(x(10),48),(x(21),47),(x(22),57),(x(15),62)],'L');line(c,[(40,41),(x(25),28)],'p',2);line(c,[(40,46),(x(20),61)],'m',2)
    c.rect(37,27,6,30,'D');c.rect(36,20,8,9,'D');line(c,[(38,22),(32,13),(29,11)],'D',2);line(c,[(42,22),(48,13),(51,11)],'D',2);c.outline();return c


def frame_mosquito(f,n):
    c=Canvas();t=f/n
    # Slender body, long legs, narrow wings and distinctive proboscis.
    d=round(5*sin(t*6*pi));poly(c,[(35,32),(17,9+d),(10,12+d),(20,28+d),(34,41)],'C');poly(c,[(41,31),(55,9-d),(63,12-d),(57,27-d),(44,40)],'W');poly(c,[(32,40),(39,34),(47,42),(40,59),(26,71),(29,56)],'D');line(c,[(32,48),(38,51)],'N',2);line(c,[(28,56),(34,59)],'N',2);poly(c,[(39,29),(48,24),(56,28),(58,37),(51,43),(42,39)],'n');c.rect(49,29,5,5,'R');line(c,[(55,35),(73,49)],'D',2);line(c,[(50,26),(56,14),(65,10)],'D',1)
    for i,x in enumerate((35,40,45)):
        line(c,[(x,40),(x-12,44+i*4),(8+i*7,62+i*2)],'D',2);line(c,[(x,42),(x+12,49+i*3),(54+i*7,72-i*3)],'D',2)
    c.outline();return c


def frame_spider(f,n):
    c=Canvas();t=f/n
    # Eight articulated legs alternate in a crawling motion.
    d=round(3*sin(t*4*pi))
    for side in (-1,1):
        for i in range(4):
            q=d if i%2==0 else -d;x=40+side*12;y=27+i*8;line(c,[(x,y),(40+side*(20+i%2*4),18+i*14+q),(40+side*(31-i%2*2),25+i*14+q)],'H',5)
    poly(c,[(23,19),(31,12),(48,12),(57,20),(61,34),(55,46),(40,50),(25,45),(19,33)],'D');poly(c,[(28,21),(37,17),(47,20),(52,28),(44,35),(31,32)],'N');poly(c,[(29,43),(38,37),(49,40),(55,49),(53,60),(40,67),(28,60),(25,50)],'H');
    for x in (32,43):c.rect(x,48,5,5,'K');c.rect(x+1,48,2,2,'W')
    c.rect(34,59,3,5,'T');c.rect(44,59,3,5,'T');c.outline();return c


def frame_snail(f,n):
    c=Canvas();t=f/n
    # A slow-moving snail extends its eyestalks above a spiral shell.
    c.rect(5,70,70,4,'G');d=round(3*sin(t*2*pi));poly(c,[(7,59),(20,53),(43,54),(53,45),(64,44),(72,52),(74,63),(65,68),(13,68)],'G');poly(c,[(13,48),(13,29),(23,17),(38,13),(53,22),(58,36),(53,52),(38,60),(23,57)],'T');line(c,[(39,51),(50,43),(50,31),(40,23),(29,25),(23,33),(26,42),(35,46),(42,40),(40,33),(33,33)],'H',4);line(c,[(59,46),(56,29-d),(54,23-d)],'G',4);line(c,[(67,45),(72,27+d),(73,21+d)],'G',4);c.rect(51,19-d,7,7,'g');c.rect(70,18+d,7,7,'g');c.rect(53,20-d,3,3,'K');c.rect(72,19+d,3,3,'K');line(c,[(66,59),(70,57)],'g',2);c.outline();return c


def frame_frog(f,n):
    c=Canvas();t=f/n
    # A crouching green frog extends its spring-like hind legs in a short hop.
    d=round(6*abs(sin(t*2*pi)));poly(c,[(20,44-d),(14,51-d),(10,63),(25,66),(32,54-d)],'g');poly(c,[(49,50-d),(62,43-d),(70,54-d),(74,66),(59,67),(47,58-d)],'g');poly(c,[(22,30-d),(39,25-d),(55,31-d),(61,47-d),(51,58-d),(30,58-d),(18,45-d)],'G');poly(c,[(28,39-d),(49,39-d),(53,52-d),(42,59-d),(30,54-d)],'Y');poly(c,[(16,26-d),(21,17-d),(31,17-d),(37,25-d),(48,25-d),(54,17-d),(64,18-d),(70,27-d),(66,40-d),(53,46-d),(30,45-d),(18,37-d)],'G');c.rect(23,21-d,9,9,'Y');c.rect(55,21-d,9,9,'Y');c.rect(26,23-d,4,5,'K');c.rect(58,23-d,4,5,'K');line(c,[(25,36-d),(42,39-d),(63,35-d)],'g',2);line(c,[(29,52-d),(27,62-d),(19,65-d)],'G',5);line(c,[(52,51-d),(54,62-d),(63,65-d)],'G',5);c.outline();return c


def frame_lizard(f,n):
    c=Canvas();t=f/n
    # An elongated lizard has four splayed feet and an undulating tapering tail.
    d=round(5*sin(t*2*pi));poly(c,[(28,31),(18,27+d),(8,34+d),(4,48+d),(9,52+d),(15,39+d),(27,42)],'g');poly(c,[(24,31),(36,24),(49,27),(57,36),(53,47),(39,52),(26,45)],'G');poly(c,[(47,29),(60,23),(69,27),(76,35),(72,43),(60,45),(51,40)],'G');c.rect(64,29,5,4,'Y');c.rect(66,29,2,4,'K');line(c,[(64,40),(74,38)],'g',1)
    for i,(x,y,side) in enumerate(((30,31,-1),(46,31,-1),(30,44,1),(46,44,1))):
        q=d//2 if i%2 else -d//2;ex=x+8+q;ey=y+side*17;line(c,[(x,y),(x-4,y+side*8),(ex,ey)],'G',5)
        for z in (-1,0,1):line(c,[(ex,ey),(ex+5,ey+z*4)],'g',2)
    for x,y in ((31,34),(38,39),(44,31),(48,42)):c.rect(x,y,4,3,'Y')
    c.outline();return c

ANIMALS_SMALL_CREATURES={
 'ant':(frame_ant,'An ant with three body regions, six moving legs and elbowed antennae.'),
 'bee':(frame_bee,'A yellow-and-black bee with rapidly beating wings and a striped abdomen.'),
 'butterfly':(frame_butterfly,'A butterfly opens and closes its symmetrical patterned wings.'),
 'mosquito':(frame_mosquito,'A slender mosquito with narrow wings, long legs and a prominent proboscis.'),
 'spider':(frame_spider,'A spider crawls using eight separately articulated legs.'),
 'snail':(frame_snail,'A snail extends its eyestalks beneath a clearly spiral-patterned shell.'),
 'frog':(frame_frog,'A green frog uses its folded hind legs for a short hop.'),
 'lizard':(frame_lizard,'An elongated green lizard has four splayed feet and a moving tapered tail.'),
}
