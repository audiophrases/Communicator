"""Individually authored quantity and selection concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_a_lot(f,n):
    c=Canvas();t=f/n
    # A large quantity of countable objects accumulates in a basket.
    for i in range(24):
        x=14+(i%6)*10;y=13+(i//6)*11
        if i<8+int(t*17):
            c.rect(x,y+3,8,7,'R');c.rect(x+2,y,4,3,'G');c.rect(x+1,y+4,2,2,'M')
    poly(c,[(6,49),(74,49),(65,73),(15,73)],'T');c.rect(6,47,68,6,'H')
    for x in range(16,66,8):line(c,[(x,54),(x,69)],'H',2)
    c.outline();return c


def frame_few(f,n):
    c=Canvas();t=f/n
    # Only a few objects remain on an otherwise empty large tray.
    c.rect(6,9,68,62,'T');c.rect(10,13,60,54,'L')
    for x,y in ((20,26),(48,44),(33,56)):
        c.rect(x-4,y-4,9,9,'B');c.rect(x-2,y-2,4,2,'C')
    d=round(2*sin(t*2*pi));line(c,[(12-d,17),(60+d,17),(60+d,64),(12-d,64),(12-d,17)],'O',2)
    c.outline();return c


def frame_much(f,n):
    c=Canvas();t=f/n
    # A large quantity of an uncountable substance fills a tall transparent container.
    c.rect(20,6,40,65,'N');c.rect(24,10,32,57,'W');h=24+round(28*min(1,t*1.7));c.rect(25,66-h,30,h,'B');c.rect(25,66-h,30,3,'C')
    for y in range(15,66,10):c.rect(49,y,7,2,'D')
    c.rect(16,71,48,4,'D');line(c,[(8,62),(8,19)],'O',3);poly(c,[(3,24),(13,24),(8,15)],'O')
    c.outline();return c


def frame_most(f,n):
    c=Canvas();t=f/n
    # A clear majority of twelve objects is highlighted together.
    for i in range(12):
        x=9+(i%4)*17;y=10+(i//4)*23;col='G' if i<9 else 'N';c.rect(x,y,13,13,col);c.rect(x+3,y+3,7,3,'W')
    d=round(2*sin(t*2*pi));line(c,[(5,5),(75,5),(75,51),(25,51),(25,69),(5,69),(5,5)],'O',2)
    c.rect(29,63,41,4,'N');c.rect(29,63,31+d,4,'G');c.outline();return c


def frame_enough(f,n):
    c=Canvas();t=f/n
    # Three cups require three servings; the available quantity meets the requirement exactly.
    for i,x in enumerate((8,32,56)):
        c.rect(x,40,16,24,'N');c.rect(x+2,43,12,19,'W');c.rect(x+2,55,12,7,'B' if t>.15+i*.2 else 'W');line(c,[(x+16,44),(x+21,44),(x+21,55),(x+16,55)],'N',3)
        if t>.15+i*.2:line(c,[(x+3,29),(x+7,34),(x+15,24)],'G',3)
    c.rect(30,5,20,13,'C');c.rect(27,8,6,7,'B');c.rect(47,8,6,7,'B');line(c,[(40,19),(40,22)],'O',2)
    c.outline();return c


def frame_both(f,n):
    c=Canvas();t=f/n
    # Exactly two objects are selected together, not just one of them.
    for x,col in ((9,'R'),(45,'B')):
        c.rect(x,18,26,34,col);c.rect(x+3,21,5,26,'W');c.rect(x+10,25,11,5,'L');c.rect(x+10,35,9,2,'L')
    d=round(2*sin(t*2*pi));line(c,[(5-d,13),(75+d,13),(75+d,57),(5-d,57),(5-d,13)],'G',3)
    for x in (21,57):line(c,[(x-5,64),(x,69),(x+8,59)],'G',3)
    c.outline();return c


def frame_each(f,n):
    c=Canvas();t=f/n
    # One token is distributed separately to each of three individuals.
    for i,x in enumerate((15,40,65)):
        c.rect(x-7,9,15,16,('S','E','S')[i]);c.rect(x-7,9,15,5,('H','h','A')[i]);c.rect(x-4,17,3,3,'K');c.rect(x+3,17,3,3,'K');c.rect(x-9,25,19,17,('B','G','P')[i]);c.rect(x-9,55,19,16,'N');c.rect(x-7,57,15,12,'W')
        if t>.08+i*.23:c.rect(x-5,60,10,7,'Y')
    x=(15,40,65)[min(2,int(t*3))];line(c,[(x,44),(x,52)],'O',2);poly(c,[(x-4,49),(x+4,49),(x,55)],'O');c.outline();return c


def frame_every(f,n):
    c=Canvas();t=f/n
    # Every item in a complete group is checked, leaving none unselected.
    for i in range(9):
        x=8+(i%3)*23;y=8+(i//3)*23;c.rect(x,y,19,19,'N');c.rect(x+3,y+3,13,13,'W')
        if i<=int(t*9):line(c,[(x+4,y+9),(x+8,y+14),(x+16,y+5)],'G',3)
    c.outline();return c

SCHOOL_QUANTITY={
 'a lot':(frame_a_lot,'A large quantity of countable objects accumulates in a basket.'),
 'few':(frame_few,'Only three objects occupy a large otherwise empty tray.'),
 'much':(frame_much,'A large quantity of an uncountable substance fills a measuring container.'),
 'most':(frame_most,'Nine of twelve objects form a highlighted majority.'),
 'enough':(frame_enough,'Three servings meet the requirement of three cups exactly.'),
 'both':(frame_both,'Exactly two objects are selected together.'),
 'each':(frame_each,'One token is distributed separately to each individual.'),
 'every':(frame_every,'Every item in a complete group is checked, leaving none out.'),
}
