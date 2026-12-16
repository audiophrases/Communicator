"""Individually authored choice, planning and decision concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_choice(f,n):
    c=Canvas();t=f/n
    # A hand chooses one of three different fruits.
    for x in (7,31,55):c.rect(x,26,19,28,'L')
    poly(c,[(10,35),(16,30),(23,34),(24,43),(17,49),(10,44)],'R');line(c,[(17,31),(18,27),(22,26)],'G',2)
    poly(c,[(33,31),(36,40),(43,44),(49,39),(48,44),(42,49),(34,46),(31,39)],'Y');c.rect(36,30,3,4,'T')
    poly(c,[(64+round(8*cos(a*pi/12)),40+round(8*sin(a*pi/12))) for a in range(24)],'O');c.rect(63,30,5,3,'G')
    u=min(1,t*1.35);x=18+round(22*u);y=10+round(12*u);poly(c,[(x-7,y),(x+8,y),(x+8,y+7),(x+2,y+7),(x+2,y+16),(x-2,y+16),(x-2,y+7),(x-7,y+7)],'S');
    if u>.95:line(c,[(33,58),(38,63),(47,55)],'G',3)
    c.outline();return c


def frame_option(f,n):
    c=Canvas();t=f/n
    # One selectable option is highlighted within a list of alternatives.
    c.rect(8,7,64,66,'W');c.rect(8,7,64,8,'B');k=min(2,int(t*3))
    for i in range(3):
        y=21+i*16;c.rect(13,y,54,13,'L' if i==k else 'N');c.rect(17,y+3,7,7,'W');
        if i==k:c.rect(19,y+5,3,3,'B')
        c.rect(29,y+4,30-i*5,3,'D')
    c.outline();return c


def frame_alternative(f,n):
    c=Canvas();t=f/n
    # A blocked route has a second usable path around the obstacle.
    c.rect(6,7,68,66,'L');line(c,[(14,64),(14,37),(65,37),(65,13)],'N',6);c.rect(34,28,12,18,'R');line(c,[(12,64),(12,17),(65,17)],'G',5);poly(c,[(59,12),(69,17),(59,22)],'G');u=min(1,t*1.35)
    if u<.48:x=12;y=64-round(47*u/.48)
    else:x=12+round(49*(u-.48)/.52);y=17
    c.rect(x-4,y-4,9,9,'B');c.outline();return c


def frame_decision(f,n):
    c=Canvas();t=f/n
    # A person considers two possible actions before selecting one.
    c.rect(28,36,24,23,'E');c.rect(28,36,24,6,'h');c.rect(33,46,3,3,'D');c.rect(44,46,3,3,'D');c.rect(24,59,32,14,'B');c.rect(7,7,28,22,'W');c.rect(45,7,28,22,'W');c.rect(12,13,18,11,'G');poly(c,[(50,22),(59,12),(68,22)],'R');c.rect(53,22,12,4,'T');poly(c,[(23,29),(30,29),(35,35)],'W');poly(c,[(50,29),(57,29),(45,35)],'W');u=min(1,t*1.35);x=40+round(22*u);y=32-round(11*u);line(c,[(40,62),(52,54),(x,y+18)],'E',4)
    if u>.9:line(c,[(53,12),(57,17),(69,9)],'G',3)
    c.outline();return c


def frame_possibility(f,n):
    c=Canvas();t=f/n
    # Several possible outcomes branch from a single starting point.
    c.rect(6,7,68,66,'L');c.rect(29,55,22,15,'B');nodes=[(18,18),(40,18),(62,18)];k=min(2,int(t*3))
    for i,(x,y) in enumerate(nodes):
        line(c,[(40,55),(40,43),(x,43),(x,y+10)],'O' if i==k else 'N',2);poly(c,[(x-4,y+12),(x,y+5),(x+4,y+12)],'O' if i==k else 'N');c.rect(x-8,8,17,14,'W');c.rect(x-4,12,9,6,('G','P','B')[i])
    c.outline();return c


def frame_chance(f,n):
    c=Canvas();t=f/n
    # A rolling die has different possible outcomes, illustrating chance.
    patterns={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]};v=1+int(t*6)%6;d=round(4*sin(t*4*pi));c.rect(15,18+d,46,46,'W');c.rect(15,60+d,46,4,'N');c.rect(57,18+d,4,42,'N')
    for x,y in patterns[v]:c.rect(36+x*12,38+d+y*12,6,6,'D')
    c.outline();return c


def frame_opportunity(f,n):
    c=Canvas();t=f/n
    # An opening door reveals an available new path.
    c.rect(26,7,47,63,'T');c.rect(31,12,37,55,'Y');poly(c,[(32,67),(67,67),(59,43),(41,43)],'W');u=min(1,t*1.35);w=round(37*(1-.8*u));poly(c,[(31,12),(31+w,14+round(7*u)),(31+w,65-round(5*u)),(31,67)],'B');c.rect(29+w,39,3,4,'Y');c.rect(10,32,13,14,'E');c.rect(10,32,13,4,'h');c.rect(7,46,19,18,'G');c.rect(10,64,6,9,'D');c.rect(20,64,6,9,'D');line(c,[(24,49),(29,42),(32,34)],'E',3);c.outline();return c


def frame_intention(f,n):
    c=Canvas();t=f/n
    # A thought bubble depicts an intended future action, before it takes place.
    c.rect(10,34,23,22,'S');c.rect(10,34,23,6,'A');c.rect(15,44,3,3,'D');c.rect(26,44,3,3,'D');c.rect(7,56,29,17,'P');c.rect(37,6,37,34,'W');c.rect(40,25,30,5,'G');c.rect(54,16,3,10,'H');poly(c,[(57,16),(70,16),(70,23),(57,23)],'R');d=round(3*sin(t*2*pi));c.rect(39,44+d,6,6,'W');c.rect(32,51+d,4,4,'W');line(c,[(34,61),(44,55),(49,46)],'S',4);c.outline();return c

IDEAS_DECISIONS={
 'choice':(frame_choice,'A hand selects one fruit from three choices.'),
 'option':(frame_option,'One selectable item is highlighted in a list of options.'),
 'alternative':(frame_alternative,'A second usable route bypasses a blocked route.'),
 'decision':(frame_decision,'A person considers two actions and makes a selection.'),
 'possibility':(frame_possibility,'Several possible outcomes branch from a common starting point.'),
 'chance':(frame_chance,'A rolling die illustrates uncertain outcomes.'),
 'opportunity':(frame_opportunity,'An opening door reveals a new path as a metaphor for opportunity.'),
 'intention':(frame_intention,'A thought bubble depicts a planned future action.'),
}
