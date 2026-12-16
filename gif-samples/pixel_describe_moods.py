"""Individual emotional and behavioural illustrations; visual verification pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_relaxed(f,n):
    c=Canvas();t=f/n
    # A resting person reclines in a hammock with closed eyes and loose limbs.
    line(c,[(7,8),(7,71)],'H',7);line(c,[(73,8),(73,71)],'H',7)
    d=round(2*sin(t*2*pi))
    poly(c,[(10,26),(24,49+d),(40,55+d),(57,48+d),(70,26),(63,56+d),(48,65+d),(32,65+d),(17,55+d)],'C')
    poly(c,[(17,31),(23,24),(33,24),(39,30),(38,40),(31,45),(21,42)],'S')
    c.rect(18,25,17,5,'H');line(c,[(24,34),(28,36),(32,34)],'K',2)
    poly(c,[(36,40),(50,40),(57,48+d),(48,55+d),(33,50+d)],'G')
    line(c,[(49,49+d),(58,44+d),(65,36+d)],'D',6)
    c.outline();return c


def frame_relaxing(f,n):
    c=Canvas();t=f/n
    # A quiet cup of tea with gently rising steam and a peaceful open book.
    poly(c,[(7,48),(23,43),(40,48),(57,43),(73,48),(70,72),(40,68),(10,72)],'W')
    line(c,[(40,48),(40,68)],'T',2)
    for y in (54,59,64):line(c,[(15,y),(33,y-2)],'N',1);line(c,[(47,y-2),(65,y)],'N',1)
    poly(c,[(24,19),(53,19),(50,39),(43,44),(33,44),(27,39)],'B')
    line(c,[(53,23),(61,23),(64,28),(61,34),(51,34)],'B',4);c.rect(29,20,19,4,'T')
    for i in range(2):
        x=33+i*11+round(2*sin(t*2*pi+i));line(c,[(x,17),(x-3,11),(x+2,5)],'N',2)
    c.outline();return c


def frame_peaceful(f,n):
    c=Canvas();t=f/n
    # A tranquil lake at sunset, with small ripples and a floating duck.
    poly(c,[(27,32),(27,22),(33,15),(46,15),(52,22),(52,32)],'Y')
    poly(c,[(3,35),(18,17),(31,35),(47,24),(62,35),(77,20),(77,46),(3,46)],'G')
    c.rect(3,43,74,30,'B');c.rect(33,46,15,3,'Y');c.rect(29,53,23,2,'O')
    for i in range(4):
        x=7+i*17+round(3*sin(t*2*pi+i));c.rect(x,65-i%2*5,10,2,'C')
    x=24+round(10*t);poly(c,[(x,53),(x+12,53),(x+19,48),(x+24,50),(x+24,58),(x+14,63),(x+5,61)],'W');c.rect(x+20,50,3,3,'K');c.rect(x+24,53,5,3,'O')
    c.outline();return c


def frame_pleased(f,n):
    c=Canvas();t=f/n
    # A gardener looks with satisfaction at a flower they have successfully grown.
    draw_portrait(c,25,9,shirt='G',shirt_sh='g',hair='A',expr='neutral')
    line(c,[(11,27),(17,24),(23,27)],'K',2);line(c,[(30,27),(36,24),(42,27)],'K',2)
    line(c,[(16,40),(25,44),(34,40)],'K',3)
    poly(c,[(49,54),(74,54),(70,73),(53,73)],'O');c.rect(47,51,29,6,'o')
    line(c,[(62,51),(62,30)],'G',4);poly(c,[(62,43),(51,34),(50,44),(62,48)],'g')
    d=round(2*sin(t*2*pi));x=62+d;y=24
    for a in range(5):
        p=a*2*pi/5;c.rect(x+round(7*cos(p))-4,y+round(7*sin(p))-4,9,9,'M')
    c.rect(x-4,y-4,9,9,'Y');c.outline();return c


def frame_shy(f,n):
    c=Canvas();t=f/n
    # A shy child peers from behind a doorway, then withdraws slightly.
    d=round(4*sin(t*2*pi));x=35+d
    draw_portrait(c,x,14,shirt='P',shirt_sh='p',hair='H',expr='neutral')
    c.rect(x-15,37,8,6,'M');c.rect(x+7,37,8,6,'M')
    line(c,[(x-9,46),(x,43),(x+9,46)],'s',2)
    c.rect(49,4,24,71,'T');c.rect(49,4,5,71,'t');c.rect(59,38,7,5,'Y')
    poly(c,[(46,51),(52,51),(55,56),(52,64),(46,63)],'S')
    c.outline();return c


def frame_silent(f,n):
    c=Canvas();t=f/n
    # A bell remains motionless beneath a clear sound-off symbol.
    poly(c,[(14,49),(21,39),(21,24),(27,14),(39,10),(51,14),(57,24),(57,39),(65,49)],'Y')
    c.rect(12,49,55,7,'O');c.rect(34,58,12,10,'y');c.rect(37,6,6,6,'T')
    d=round(2*sin(t*2*pi));line(c,[(9,70-d),(70,8-d)],'R',6)
    c.outline();return c


def frame_polite(f,n):
    c=Canvas();t=f/n
    # A person holds a door open and gestures for another person to enter first.
    c.rect(54,5,21,70,'T');c.rect(58,9,17,62,'t');c.rect(57,38,5,4,'Y')
    for x,col,hair in ((18,'B','H'),(43,'G','h')):
        c.rect(x-6,17,13,13,'S');c.rect(x-6,17,13,4,hair);c.rect(x-7,30,15,23,col)
        c.rect(x-4,24,3,3,'K');line(c,[(x-4,53),(x-4,70)],'D',5);line(c,[(x+4,53),(x+4,70)],'D',5)
    line(c,[(49,35),(57,38)],'S',4)
    d=round(3*sin(t*2*pi));line(c,[(38,35),(31,40),(24,37+d)],'E',4)
    poly(c,[(28,8),(40,8),(40,12),(45,12),(34,19),(23,12),(28,12)],'G')
    c.outline();return c


def frame_rude(f,n):
    c=Canvas();t=f/n
    # One speaker interrupts another; the abrupt speech bubble overlaps the first.
    draw_portrait(c,20,25,shirt='B',shirt_sh='b',hair='A',expr='neutral')
    draw_portrait(c,60,25,shirt='R',shirt_sh='r',hair='h',expr='neutral')
    poly(c,[(5,8),(29,8),(34,14),(34,24),(20,24),(15,30),(15,24),(5,24)],'W')
    c.rect(10,13,17,2,'N');c.rect(10,18,12,2,'N')
    d=round(3*sin(t*4*pi));poly(c,[(32,10+d),(39,6+d),(48,9+d),(57,3+d),(63,10+d),(75,9+d),(72,20+d),(76,26+d),(60,26+d),(58,32+d),(48,26+d),(32,26+d)],'Y')
    c.rect(51,11+d,5,9,'R');c.rect(51,22+d,5,3,'R')
    c.outline();return c

MOODS={
 'relaxed':(frame_relaxed,'A person rests comfortably in a hammock with closed eyes and loose limbs.'),
 'relaxing':(frame_relaxing,'A warm drink and open book suggest a calming leisure activity.'),
 'peaceful':(frame_peaceful,'A quiet sunset lake has gentle ripples and a floating duck.'),
 'pleased':(frame_pleased,'A gardener smiles with satisfaction at a successfully grown flower.'),
 'shy':(frame_shy,'A blushing child cautiously peers from behind a doorway.'),
 'silent':(frame_silent,'A motionless bell is crossed by a sound-off mark.'),
 'polite':(frame_polite,'A person holds the door and invites another person to go first.'),
 'rude':(frame_rude,'A speaker interrupts another person with an abrupt overlapping speech bubble.'),
}
