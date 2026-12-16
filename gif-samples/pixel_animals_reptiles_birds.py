"""Individual reptile, bird and animal anatomy illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_snake(f,n):
    c=Canvas();t=f/n
    # A limbless snake travels in an S-shaped curve with a flickering forked tongue.
    pts=[(7+i*2,round(46+15*sin(i*.22-t*2*pi))) for i in range(29)]
    for i in range(len(pts)-1):
        line(c,[pts[i],pts[i+1]],'G',min(13,3+i//2))
    for i in range(7,28,5):
        x,y=pts[i];c.rect(x-2,y-3,5,6,'g')
    x,y=pts[-1];poly(c,[(x-7,y-6),(x+3,y-9),(x+10,y-4),(x+10,y+4),(x+3,y+8),(x-7,y+6)],'G');c.rect(x+2,y-5,4,4,'Y');c.rect(x+4,y-5,1,4,'K')
    if int(t*6)%2==0:
        line(c,[(x+10,y),(x+13,y)],'R',1);line(c,[(x+13,y),(x+15,y-2)],'R',1);line(c,[(x+13,y),(x+15,y+2)],'R',1)
    c.outline();return c


def frame_crocodile(f,n):
    c=Canvas();t=f/n
    # A long reptile with armoured back, broad toothed jaws and a heavy tail.
    d=round(4*sin(t*2*pi));poly(c,[(28,36),(17,32),(5,23+d),(9,36+d),(22,49),(34,48)],'g');poly(c,[(26,32),(38,27),(51,31),(58,42),(49,53),(31,53),(23,43)],'G')
    for x in (28,36,44,52):poly(c,[(x-3,32),(x,24),(x+4,32)],'g')
    for x,y in ((30,47),(43,47),(32,34),(46,34)):line(c,[(x,y),(x-4,y+11),(x+5,y+15)],'g',5)
    poly(c,[(48,29),(60,26),(68,31),(76,34),(76,42),(56,44),(48,39)],'G');c.rect(58,27,6,6,'Y');c.rect(60,28,2,4,'K');c.rect(71,34,3,3,'g');a=round(6*abs(sin(t*2*pi)));poly(c,[(52,41),(76,43+a),(73,49+a),(56,49),(49,45)],'Y');line(c,[(55,42),(75,43+a)],'K',2)
    for x in (58,64,70):poly(c,[(x,41),(x+4,42),(x+2,46)],'W')
    c.outline();return c


def frame_parrot(f,n):
    c=Canvas();t=f/n
    # A scarlet macaw perches, with a large curved beak and long coloured tail feathers.
    line(c,[(6,58),(73,58)],'H',7);poly(c,[(30,43),(42,43),(33,74),(24,74)],'B');poly(c,[(40,42),(47,44),(45,72),(37,72)],'R');poly(c,[(23,27),(39,22),(52,32),(55,44),(44,55),(30,55),(21,43)],'R');d=round(3*sin(t*2*pi));poly(c,[(23,29),(34,26),(43,37+d),(40,49),(28,48),(21,40)],'Y');poly(c,[(24,39),(38,39+d),(40,49),(30,52)],'B');poly(c,[(38,19),(45,10),(58,10),(67,18),(67,29),(58,36),(45,33)],'R');poly(c,[(53,15),(63,16),(65,24),(60,30),(51,25)],'W');c.rect(57,18,4,4,'K');poly(c,[(64,16),(72,20),(75,29),(70,35),(65,28)],'D');poly(c,[(63,17),(70,19),(71,25),(65,25)],'L');line(c,[(34,52),(34,60),(39,60)],'N',3);line(c,[(45,52),(45,60),(50,60)],'N',3);c.outline();return c


def frame_penguin(f,n):
    c=Canvas();t=f/n
    # An upright black-and-white penguin waddles on ice using short flippers.
    c.rect(5,70,70,5,'C');d=round(3*sin(t*4*pi));poly(c,[(23,31),(29,19),(50,19),(58,32),(61,56),(52,68),(28,68),(19,55)],'D');poly(c,[(29,31),(40,25),(51,31),(55,53),(47,65),(32,65),(25,53)],'W');poly(c,[(23,32),(15,40+d),(10,56+d),(17,59+d),(27,47)],'D');poly(c,[(57,32),(65,40-d),(70,56-d),(63,59-d),(53,47)],'D');poly(c,[(26,12),(34,5),(47,5),(55,13),(56,25),(48,34),(31,34),(23,25)],'D');poly(c,[(30,15),(37,12),(40,20),(44,12),(51,15),(51,26),(40,30),(29,26)],'W');c.rect(33,18,4,4,'K');c.rect(45,18,4,4,'K');poly(c,[(34,24),(46,24),(40,32)],'O');c.rect(24+d,67,13,6,'O');c.rect(43-d,67,13,6,'O');c.outline();return c


def frame_feather(f,n):
    c=Canvas();t=f/n
    # A single feather drifts gently, with a central shaft and angled barbs.
    d=round(4*sin(t*2*pi));poly(c,[(18+d,59),(13+d,43),(20+d,25),(35+d,12),(60+d,5),(62+d,25),(54+d,42),(40+d,56),(24+d,61)],'C');poly(c,[(18+d,59),(35+d,39),(60+d,5),(62+d,25),(54+d,42),(40+d,56),(24+d,61)],'B');line(c,[(12+d,73),(29+d,51),(45+d,28),(60+d,5)],'L',3)
    for i in range(5):
        x=24+d+i*6;y=57-i*8;line(c,[(x,y),(x-8,y-10)],'W',1);line(c,[(x,y),(x+11,y-3)],'b',1)
    c.outline();return c


def frame_wing(f,n):
    c=Canvas();t=f/n
    # A large isolated bird wing flexes at its elbow; individual primary feathers remain visible.
    d=round(5*sin(t*2*pi));poly(c,[(10,58),(14,37),(31,27),(54,12+d),(72,6+d),(74,16+d),(68,30+d),(57,49+d),(36,63),(21,67)],'T');poly(c,[(14,49),(26,36),(43,29+d),(56,24+d),(52,39+d),(32,54),(21,60)],'L');
    for i in range(5):
        x=34+i*7;y=58-i*9+d;line(c,[(x-10,y-14),(x,y),(x+4,y+2)],'H',2)
    line(c,[(14,51),(22,40),(38,33),(54,22+d)],'H',2);c.outline();return c


def frame_tail(f,n):
    c=Canvas();t=f/n
    # A close view of a cat's rear body draws attention to its moving tail.
    poly(c,[(8,31),(26,21),(43,25),(51,41),(48,62),(15,62),(7,49)],'T');c.rect(15,57,9,16,'T');c.rect(35,57,9,16,'H');d=round(5*sin(t*2*pi));line(c,[(44,36),(57,38),(66,28),(66+d//2,16),(56+d,9)],'O',9);line(c,[(51,37),(60,35),(65,27),(65+d//2,16)],'Y',2);poly(c,[(54,48),(70,48),(70,43),(76,51),(70,59),(70,54),(54,54)],'B');c.outline();return c


def frame_fur(f,n):
    c=Canvas();t=f/n
    # Close-up of a furry animal coat, with individual strands moving under a passing hand.
    poly(c,[(7,14),(20,9),(38,11),(54,8),(73,17),(73,66),(59,73),(42,69),(21,74),(7,65)],'T');d=round(3*sin(t*2*pi));
    for j in range(5):
        for i in range(7):
            x=12+i*9;y=19+j*10;line(c,[(x-2,y+4),(x,y-3),(x+3+d,y-7)],'H' if (i+j)%2 else 'L',2)
    x=14+round(21*sin(t*pi));poly(c,[(x,6),(x+13,6),(x+17,18),(x+23,23),(x+22,30),(x+15,29),(x+9,20),(x+5,23),(x+2,17)],'S');c.outline();return c

ANIMALS_REPTILES_BIRDS={
 'snake':(frame_snake,'A limbless snake moves in an S-shaped curve and flicks a forked tongue.'),
 'crocodile':(frame_crocodile,'A crocodile has an armoured back, heavy tail and broad jaws that open slightly.'),
 'parrot':(frame_parrot,'A scarlet macaw with brightly coloured feathers and a curved beak perches on a branch.'),
 'penguin':(frame_penguin,'A black-and-white penguin waddles on ice with its flippers extended.'),
 'feather':(frame_feather,'A single feather with a central shaft and angled barbs drifts gently.'),
 'wing':(frame_wing,'An isolated bird wing flexes, displaying its layered flight feathers.'),
 'tail':(frame_tail,'A highlighted cat tail curls and moves behind the animal.'),
 'fur':(frame_fur,'A close-up of individual furry strands moves as a hand strokes the coat.'),
}
