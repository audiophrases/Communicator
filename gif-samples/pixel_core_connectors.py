"""Core conjunctions and prepositions: explicit relationships and spatial contrasts."""
from generate_pixel_direct import Canvas, draw_person, draw_arrow_right
from pixel_core_actions import poly, line, apple, gift
from pixel_core_needs import ball
from pixel_core_movement import progress
from pixel_core_mental import tick


def frame_and(f,n):
    t=f/n;c=Canvas()
    # Two distinct objects both belong to the same selection.
    apple(c,10,31);ball(c,51,30)
    c.rect(37,34,5,16,'g');c.rect(31,40,17,5,'g')
    c.rect(8,63,64,3,'G');c.rect(8,57,3,9,'G');c.rect(69,57,3,9,'G')
    if .25<t<.75:
        c.rect(12,60,55,2,'Y')
    c.outline();return c


def frame_but(f,n):
    t=f/n;c=Canvas()
    # Desired outdoor activity, contrasted with a conflicting real condition.
    ball(c,7,30)
    poly(c,[(9,9),(20,9),(25,14),(25,25),(20,30),(9,30),(4,25),(4,14)],'Y')
    for a,b in [((14,1),(14,6)),((1,18),(3,18)),((27,18),(30,18)),((4,5),(8,9)),((25,6),(28,3))]:line(c,[a,b],'O',2)
    # Central barrier marks opposition, not simple addition.
    c.rect(36,8,7,63,'O')
    poly(c,[(48,25),(48,18),(54,14),(57,7),(67,7),(73,13),(78,18),(78,25)],'n')
    dy=round(8*progress(t,.12,.8))
    for x,y in [(51,33),(65,35),(73,29),(56,48),(70,51)]:
        line(c,[(x,y+dy),(x-3,y+dy+7)],'B',3)
    c.outline();return c


def frame_in(f,n):
    t=f/n;c=Canvas()
    # Ball descends through the opening of a transparent-sided container.
    y=round(3+33*progress(t,.15,.7))
    c.rect(15,35,50,35,'N');c.rect(18,38,44,28,'C')
    ball(c,30,y)
    # Front lip and side edges establish a visible inside/outside boundary.
    c.rect(13,34,7,39,'b');c.rect(61,34,7,39,'b');c.rect(13,68,55,6,'b')
    c.rect(20,66,41,3,'B')
    if .12<t<.6:
        poly(c,[(70,10),(75,10),(75,22),(79,22),(73,30),(67,22),(70,22)],'O')
    c.outline();return c


def frame_to(f,n):
    t=f/n;c=Canvas()
    # Journey ends at a fixed named-by-picture destination, not at a speaker.
    c.rect(5,70,70,3,'n')
    poly(c,[(51,31),(65,16),(79,31)],'R')
    c.rect(54,31,22,38,'T');c.rect(63,49,9,20,'t');c.rect(57,36,8,8,'C')
    x=round(13+28*progress(t,.15,.75))
    draw_person(c,x,25,shirt='G',shirt_sh='g',hair='H',walk_phase=(1 if f%2 else -1) if .15<t<.75 else 0)
    draw_arrow_right(c,15,7,shaft=27,col='O')
    c.outline();return c


def frame_with(f,n):
    t=f/n;c=Canvas()
    # Companions walk side by side, maintaining their separation and joining hands.
    p=round(10*progress(t,.12,.8))
    x1,x2=20+p,48+p
    phase=(1 if f%2 else -1) if .12<t<.8 else 0
    draw_person(c,x1,23,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy',walk_phase=phase)
    draw_person(c,x2,23,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy',walk_phase=phase)
    line(c,[(x1+6,44),(x1+11,49),(x1+14,48)],'E',5)
    line(c,[(x2-6,44),(x2-11,49),(x1+14,48)],'S',5)
    c.rect(8,72,65,3,'n')
    c.outline();return c


def frame_for(f,n):
    t=f/n;c=Canvas()
    # A present has an intended recipient; it remains on the table throughout.
    draw_person(c,61,24,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    c.rect(5,62,38,5,'T');c.rect(8,67,5,9,'t');c.rect(35,67,5,9,'t')
    c.rect(10,36,28,25,'R');c.rect(21,36,6,25,'Y');c.rect(10,44,28,5,'Y');c.rect(8,33,32,5,'r')
    # Gift tag carries a miniature portrait matching the intended recipient.
    poly(c,[(19,10),(42,10),(46,14),(46,29),(42,33),(19,33)],'W')
    c.rect(26,13,12,10,'A');c.rect(28,16,8,8,'S');c.rect(25,24,14,6,'G')
    line(c,[(21,32),(25,36)],'n',2)
    if .2<t<.8:draw_arrow_right(c,43,9,shaft=12,col='O')
    c.outline();return c

CORE_CONNECTORS={
 'and':(frame_and,'An apple and a ball are both selected with a joining plus sign and shared bracket.'),
 'but':(frame_but,'An outdoor play activity contrasts with an opposing rainy condition, separated by a barrier.'),
 'in':(frame_in,'A ball moves from outside into the interior of a transparent-sided box.'),
 'to':(frame_to,'A person travels toward a fixed house destination, identified by a directional arrow.'),
 'with':(frame_with,'Two companions join hands and walk side by side together.'),
 'for':(frame_for,'A gift stays on a table with a portrait tag identifying its intended recipient.'),
}
