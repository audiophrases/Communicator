"""Individually authored people and identity scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_boy(f,n):
    c=Canvas();t=f/n
    # A young boy stands with a football under one arm.
    poly(c,[(23,7),(44,7),(54,16),(54,34),(44,43),(23,43),(13,34),(13,16)],'S')
    poly(c,[(13,16),(23,6),(44,6),(54,16),(54,23),(42,17),(31,19),(23,16),(13,25)],'H')
    c.rect(23,26,4,4,'K');c.rect(41,26,4,4,'K');line(c,[(25,35),(34,39),(43,35)],'K',2)
    c.rect(16,43,35,18,'G');line(c,[(24,61),(23,73)],'D',8);line(c,[(43,61),(44,73)],'D',8)
    d=round(2*sin(t*2*pi));x=60;y=51+d
    poly(c,[(x+round(12*cos(i*pi/8)),y+round(12*sin(i*pi/8))) for i in range(16)],'W')
    poly(c,[(x-4,y-4),(x+3,y-5),(x+6,y+1),(x,y+6),(x-6,y+1)],'K');c.rect(x+7,y-7,4,5,'K');c.rect(x-10,y+4,4,5,'K')
    line(c,[(48,45),(54,59),(64,59+d)],'S',5);c.outline();return c


def frame_girl(f,n):
    c=Canvas();t=f/n
    # A young girl carries a colourful kite, with her hair moving slightly in the breeze.
    c.rect(9,12,39,39,'h');c.rect(7,28,8,22,'h');c.rect(44,28,8,22,'h')
    poly(c,[(17,18),(40,18),(46,27),(44,39),(36,45),(23,45),(15,39),(12,27)],'E')
    c.rect(21,28,4,4,'K');c.rect(35,28,4,4,'K');line(c,[(23,37),(29,40),(36,37)],'K',2)
    c.rect(15,45,31,18,'C');line(c,[(23,63),(21,73)],'D',7);line(c,[(38,63),(40,73)],'D',7)
    d=round(3*sin(t*2*pi));poly(c,[(61,4+d),(76,20+d),(61,39+d),(48,20+d)],'R');poly(c,[(61,4+d),(61,39+d),(48,20+d)],'Y')
    line(c,[(61,39+d),(55,45),(54,55)],'D',1);line(c,[(43,48),(54,55)],'E',5)
    c.rect(8,28+d,5,4,'M');c.outline();return c


def frame_man(f,n):
    c=Canvas();t=f/n
    # Adult male portrait with a relaxed natural expression and occasional blink.
    poly(c,[(24,7),(55,7),(64,18),(64,38),(53,48),(27,48),(16,38),(16,18)],'E')
    poly(c,[(16,18),(23,6),(51,4),(64,15),(64,23),(51,18),(38,19),(27,15),(16,25)],'h')
    c.rect(26,26,6,4,'K');c.rect(48,26,6,4,'K');poly(c,[(27,40),(39,43),(53,39),(52,47),(40,51),(28,47)],'H')
    c.rect(34,48,13,9,'E');poly(c,[(34,53),(22,53),(8,62),(5,74),(75,74),(72,62),(58,53),(47,53),(40,59)],'B')
    if f%20 in (9,10):c.rect(25,26,8,4,'E');c.rect(47,26,8,4,'E');line(c,[(25,28),(32,28)],'K',1);line(c,[(47,28),(54,28)],'K',1)
    c.outline();return c


def frame_woman(f,n):
    c=Canvas();t=f/n
    # Adult female portrait with natural facial expression and slight hair movement.
    poly(c,[(22,8),(53,8),(65,20),(65,45),(56,55),(24,55),(13,45),(13,20)],'A')
    poly(c,[(24,18),(51,18),(58,28),(56,40),(46,49),(33,49),(23,40),(20,28)],'S')
    poly(c,[(18,20),(26,9),(49,8),(61,19),(57,29),(47,19),(36,23),(24,27),(21,43),(15,43)],'H')
    c.rect(29,31,5,4,'K');c.rect(45,31,5,4,'K');line(c,[(33,41),(40,44),(47,41)],'K',2)
    c.rect(34,48,13,9,'S');poly(c,[(34,53),(22,54),(9,63),(5,74),(75,74),(71,63),(58,54),(47,53),(40,60)],'G')
    d=round(2*sin(t*2*pi));poly(c,[(56,29),(65,24),(65+d,49),(58,55),(55,47)],'A')
    c.outline();return c


def frame_kid(f,n):
    c=Canvas();t=f/n
    # A playful kid jumps over a chalk hopscotch grid.
    for i,(x,y) in enumerate(((30,61),(18,48),(43,48),(30,35))):
        c.rect(x,y,20,12,'N');c.rect(x+2,y+2,16,8,'W')
    d=round(6*abs(sin(t*2*pi)));x=39;y=5-d//2
    c.rect(x-9,y,18,18,'E');c.rect(x-9,y,18,6,'h');c.rect(x-5,y+9,3,3,'K');c.rect(x+3,y+9,3,3,'K');line(c,[(x-4,y+14),(x,y+16),(x+4,y+14)],'K',1)
    c.rect(x-11,y+18,22,18,'O');line(c,[(x-9,y+20),(x-19,y+13)],'E',4);line(c,[(x+9,y+20),(x+19,y+13)],'E',4)
    line(c,[(x-5,y+36),(x-9,y+47-d)],'B',5);line(c,[(x+5,y+36),(x+10,y+47-d)],'B',5)
    c.outline();return c


def frame_guy(f,n):
    c=Canvas();t=f/n
    # A casually dressed young man greets the viewer with a small wave.
    poly(c,[(20,10),(43,10),(51,18),(51,34),(43,43),(20,43),(12,34),(12,18)],'S');c.rect(16,10,31,7,'H')
    c.rect(24,26,4,4,'K');c.rect(39,26,4,4,'K');line(c,[(24,36),(32,39),(40,36)],'K',2)
    poly(c,[(19,43),(43,43),(55,53),(51,73),(10,73),(8,54)],'C');line(c,[(25,43),(32,55),(39,43)],'c',3)
    d=round(3*sin(t*2*pi));line(c,[(49,55),(60,44),(62+d,29)],'S',6);c.rect(58+d,19,10,13,'S');c.rect(12,57,9,13,'c')
    c.outline();return c


def frame_lady(f,n):
    c=Canvas();t=f/n
    # A respectfully portrayed woman wearing a neat coat and carrying a handbag.
    poly(c,[(24,7),(48,7),(57,16),(57,36),(48,45),(24,45),(15,36),(15,16)],'H')
    poly(c,[(24,16),(48,16),(52,25),(50,36),(41,43),(31,43),(22,36),(20,25)],'S')
    c.rect(26,25,4,4,'K');c.rect(42,25,4,4,'K');line(c,[(29,36),(36,39),(43,36)],'K',2)
    poly(c,[(24,45),(48,45),(60,55),(57,74),(14,74),(12,55)],'P');poly(c,[(25,45),(36,59),(47,45),(45,64),(28,64)],'W')
    d=round(2*sin(t*2*pi));c.rect(57,59+d,17,14,'T');line(c,[(61,59+d),(61,52+d),(70,52+d),(70,59+d)],'H',2);line(c,[(53,48),(64,54+d)],'S',5)
    c.outline();return c


def frame_teenage(f,n):
    c=Canvas();t=f/n
    # The teenage age range is represented by successive ages thirteen through nineteen.
    c.rect(5,11,70,20,'W');c.rect(5,11,70,5,'B')
    for i in range(7):c.rect(8+i*9,20,7,7,'G' if i<=int(t*8) else 'N')
    # Compact pixel numerals 13 and 19 mark the endpoints.
    for x in (8,54):c.rect(x+2,35,3,11,'D');c.rect(x,35,5,3,'D')
    for x,y,w,h in ((17,35,7,2),(22,37,2,7),(17,39,7,2),(17,44,7,2),(63,35,7,2),(63,37,2,4),(68,37,2,9),(63,39,7,2),(63,44,7,2)):c.rect(x,y,w,h,'D')
    c.rect(32,43,17,16,'E');c.rect(32,43,17,5,'h');c.rect(36,51,3,3,'K');c.rect(43,51,3,3,'K');c.rect(29,59,23,15,'P')
    line(c,[(16,49),(16,54),(29,54)],'O',2);line(c,[(63,49),(63,54),(52,54)],'O',2)
    c.outline();return c

IDENTITY_PEOPLE={
 'boy':(frame_boy,'A young boy stands with a football under one arm.'),
 'girl':(frame_girl,'A young girl holds a colourful kite.'),
 'man':(frame_man,'An adult male portrait with a natural blink.'),
 'woman':(frame_woman,'An adult female portrait with slight natural hair movement.'),
 'kid':(frame_kid,'A playful child jumps over a hopscotch grid.'),
 'guy':(frame_guy,'A casually dressed young man gives a friendly wave.'),
 'lady':(frame_lady,'A woman in a neat coat carries a handbag.'),
 'teenage':(frame_teenage,'An adolescent portrait is associated with the age range thirteen to nineteen.'),
}
