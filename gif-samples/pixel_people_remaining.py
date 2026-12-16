"""Individual scenes for remaining non-pronoun people concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_dad(f,n):
    c=Canvas();t=f/n
    # A child rides on Dad's shoulders during a playful family outing.
    poly(c,[(29,31),(49,31),(57,39),(57,51),(49,59),(29,59),(21,51),(21,39)],'E');c.rect(25,31,28,6,'h');c.rect(31,43,4,4,'K');c.rect(45,43,4,4,'K');line(c,[(31,51),(39,55),(47,51)],'K',2)
    poly(c,[(29,59),(49,59),(63,68),(63,75),(15,75),(15,68)],'B')
    d=round(2*sin(t*2*pi));c.rect(31,5+d,17,17,'S');c.rect(31,5+d,17,5,'H');c.rect(35,13+d,3,3,'K');c.rect(43,13+d,3,3,'K');c.rect(29,22+d,21,15,'G')
    line(c,[(32,36+d),(23,43),(23,57)],'D',6);line(c,[(47,36+d),(56,43),(56,57)],'D',6)
    line(c,[(21,64),(17,49),(23,48)],'E',5);line(c,[(57,64),(61,49),(56,48)],'E',5)
    c.outline();return c


def frame_mum(f,n):
    c=Canvas();t=f/n
    # Mum hugs her child, emphasizing the familiar affectionate relationship.
    poly(c,[(19,6),(44,6),(54,17),(54,40),(45,49),(19,49),(9,40),(9,17)],'A')
    poly(c,[(20,16),(43,16),(48,25),(46,36),(38,43),(27,43),(18,36),(15,25)],'S');c.rect(23,26,4,4,'K');c.rect(37,26,4,4,'K');line(c,[(24,35),(32,39),(40,35)],'K',2)
    c.rect(10,49,45,24,'G');c.rect(45,33,23,22,'E');c.rect(45,33,23,6,'h');c.rect(50,44,4,4,'K');c.rect(61,44,4,4,'K');line(c,[(51,50),(56,53),(62,50)],'K',1);c.rect(41,55,31,18,'Y')
    d=round(2*sin(t*2*pi));line(c,[(18,53),(30,65),(56,61+d)],'S',8);line(c,[(67,59),(56,65),(39,60)],'E',5)
    c.outline();return c


def frame_death(f,n):
    c=Canvas();t=f/n
    # A memorial candle beside a headstone represents death respectfully, without distressing imagery.
    poly(c,[(11,66),(11,24),(17,14),(27,9),(38,9),(49,14),(55,24),(55,66)],'N');c.rect(15,27,36,35,'n');c.rect(22,33,23,3,'D');c.rect(26,41,15,3,'D');c.rect(20,49,27,3,'D');c.rect(5,66,57,8,'D')
    c.rect(61,52,13,22,'W');c.rect(61,56,13,3,'N');c.rect(66,48,3,5,'K')
    d=round(2*sin(t*4*pi));poly(c,[(67,33+d),(74,43),(72,49),(62,49),(60,43)],'O');poly(c,[(67,40+d),(70,47),(64,47)],'Y')
    c.outline();return c


def frame_youth(f,n):
    c=Canvas();t=f/n
    # Young people gather outdoors with their backpacks and a skateboard.
    for i,(x,y,col,skin,hair) in enumerate(((15,14,'G','E','h'),(40,8,'P','S','A'),(64,19,'B','S','H'))):
        c.rect(x-8,y,17,17,skin);c.rect(x-8,y,17,5,hair);c.rect(x-4,y+9,3,3,'K');c.rect(x+3,y+9,3,3,'K');c.rect(x-10,y+17,21,23,col);c.rect(x-12,y+19,6,16,'O');line(c,[(x-5,y+40),(x-5,66)],'D',5);line(c,[(x+5,y+40),(x+5,66)],'D',5)
    d=round(3*sin(t*2*pi));line(c,[(35,30),(29,22+d)],'S',4);line(c,[(44,30),(51,22-d)],'S',4)
    c.rect(39,70,34,4,'R');c.rect(44,74,5,4,'K');c.rect(63,74,5,4,'K');c.outline();return c


def frame_sir(f,n):
    c=Canvas();t=f/n
    # A gentleman is respectfully addressed in a polite formal encounter.
    poly(c,[(36,9),(56,9),(64,17),(64,33),(56,41),(36,41),(28,33),(28,17)],'E');c.rect(32,9,28,7,'N');c.rect(38,25,4,4,'K');c.rect(54,25,4,4,'K');line(c,[(40,33),(46,36),(54,33)],'K',2)
    poly(c,[(36,41),(56,41),(70,54),(70,74),(22,74),(22,54)],'D');poly(c,[(36,41),(46,54),(56,41),(53,65),(39,65)],'W');poly(c,[(44,47),(48,47),(50,61),(46,66),(42,61)],'B')
    c.rect(5,22,14,15,'S');c.rect(5,22,14,4,'H');c.rect(15,30,3,3,'K');c.rect(4,37,18,29,'G')
    d=round(2*sin(t*2*pi));line(c,[(17,41),(24,49),(29,45+d)],'S',4);poly(c,[(8,5),(26,5),(26,16),(17,16),(13,21),(13,16),(8,16)],'W');c.rect(11,9,12,2,'N')
    c.outline();return c


def frame_male(f,n):
    c=Canvas();t=f/n
    # Conventional male gender/sex symbol, paired with a person rather than occupational stereotypes.
    c.rect(8,19,25,25,'E');c.rect(8,19,25,7,'h');c.rect(13,32,4,4,'K');c.rect(26,32,4,4,'K');c.rect(5,44,31,28,'G')
    x,y=54,43;r=15
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'B',5);line(c,[(65,32),(74,23)],'B',5);line(c,[(63,23),(74,23),(74,34)],'B',5)
    d=round(2*sin(t*2*pi));line(c,[(45,13-d),(45,23+d)],'Y',2);line(c,[(40-d,18),(50+d,18)],'Y',2)
    c.outline();return c


def frame_female(f,n):
    c=Canvas();t=f/n
    # Conventional female gender/sex symbol alongside an ordinary adult portrait.
    c.rect(7,15,29,33,'H');c.rect(12,21,19,22,'S');c.rect(15,31,4,4,'K');c.rect(25,31,4,4,'K');line(c,[(17,39),(22,41),(28,39)],'K',1);c.rect(6,48,31,25,'B')
    x,y=56,29;r=14
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'P',5);line(c,[(56,43),(56,66)],'P',5);line(c,[(46,54),(66,54)],'P',5)
    d=round(2*sin(t*2*pi));line(c,[(72,5-d),(72,15+d)],'Y',2);line(c,[(67-d,10),(77+d,10)],'Y',2)
    c.outline();return c


def frame_relative(f,n):
    c=Canvas();t=f/n
    # An identified person belongs to an extended family tree.
    for i,(x,y) in enumerate(((29,4),(51,4),(15,29),(40,29),(65,29),(15,55),(65,55))):
        col=('B','G','P')[i%3];skin='E' if i%2 else 'S';c.rect(x-6,y,13,12,skin);c.rect(x-6,y,13,4,'N' if i<2 else 'H');c.rect(x-3,y+6,3,2,'K');c.rect(x+2,y+6,3,2,'K');c.rect(x-8,y+12,17,10,col)
    line(c,[(29,27),(29,26),(65,26),(65,29)],'D',2);line(c,[(15,29),(15,26),(29,26)],'D',2);line(c,[(40,26),(40,29)],'D',2);line(c,[(15,51),(15,55)],'D',2);line(c,[(65,51),(65,55)],'D',2)
    d=round(2*sin(t*2*pi));line(c,[(54-d,52),(76+d,52),(76+d,77),(54-d,77),(54-d,52)],'O',2)
    c.outline();return c

REMAINING_PEOPLE={
 'dad':(frame_dad,'A child rides on Dad’s shoulders during a family outing.'),
 'mum':(frame_mum,'Mum affectionately hugs her child.'),
 'death':(frame_death,'A memorial candle beside a headstone respectfully represents death.'),
 'youth':(frame_youth,'Young people gather outdoors with backpacks and a skateboard.'),
 'sir':(frame_sir,'A gentleman is addressed during a polite formal encounter.'),
 'male':(frame_male,'The conventional male symbol accompanies a neutral person portrait.'),
 'female':(frame_female,'The conventional female symbol accompanies an ordinary adult portrait.'),
 'relative':(frame_relative,'One relative is highlighted in an extended family tree.'),
}
