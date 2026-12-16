"""Causal relations, necessity and unexpected obstacles."""
from generate_pixel_direct import Canvas, draw_person, draw_arrow_right, draw_portrait
from pixel_core_actions import poly, line
from pixel_core_questions import question, bubble
from pixel_core_needs import thought, ball
from pixel_core_movement import progress
from pixel_core_mental import tick


def rain(c,x,y,t):
    poly(c,[(x,y+19),(x,y+11),(x+8,y+7),(x+12,y),(x+22,y),(x+29,y+7),(x+35,y+9),(x+35,y+19)],'n')
    dy=round(4*(t*2%1))
    for dx,yy in ((4,24),(16,28),(29,23),(9,40),(23,43)):
        line(c,[(x+dx,y+yy+dy),(x+dx-3,y+yy+dy+7)],'B',3)


def umbrella(c,x,y):
    poly(c,[(x,y+18),(x+4,y+9),(x+11,y+3),(x+20,y),(x+29,y+3),(x+36,y+9),(x+40,y+18),(x+31,y+16),(x+21,y+18),(x+11,y+16)],'R')
    line(c,[(x+20,y+18),(x+20,y+42),(x+16,y+46),(x+12,y+42)],'n',3)
    line(c,[(x+20,y+1),(x+12,y+8),(x+11,y+16)],'r',1)
    line(c,[(x+20,y+1),(x+28,y+8),(x+31,y+16)],'r',1)


def frame_because(f,n):
    t=f/n;c=Canvas()
    # Cause: rain. Consequence: opening an umbrella. Arrow links the two.
    rain(c,2,8,t)
    draw_arrow_right(c,27,30,shaft=12,col='O')
    draw_person(c,61,35,shirt='G',shirt_sh='g',hair='h',expr='happy')
    if t<.24:
        line(c,[(64,25),(64,56)],'R',5)
    else:
        umbrella(c,39,9)
    c.outline();return c


def frame_why(f,n):
    t=f/n;c=Canvas()
    # The known consequence is visible; its cause is explicitly unknown.
    bubble(c,2,5,31,45)
    question(c,10,11,3,'P' if .25<t<.75 else 'p')
    draw_arrow_right(c,28,30,shaft=12,col='O')
    draw_person(c,61,35,shirt='G',shirt_sh='g',hair='h',expr='happy')
    umbrella(c,39,9)
    c.outline();return c


def frame_but(f,n):
    t=f/n;c=Canvas()
    # A specific intention is contradicted by a visible obstacle.
    draw_person(c,18,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy' if t<.43 else 'puzzled')
    ball(c,32,49)
    thought(c,3,1,32,24)
    poly(c,[(16,4),(22,4),(26,8),(26,14),(22,18),(16,18),(12,14),(12,8)],'Y')
    if t<.35:
        draw_arrow_right(c,38,33,shaft=18,col='O')
    else:
        # Rain interrupts the planned outdoor game.
        rain(c,44,6,t)
        c.rect(43,43,5,25,'R')
    c.outline();return c


def key(c,x,y):
    poly(c,[(x,y+5),(x+5,y),(x+13,y),(x+18,y+5),(x+18,y+11),(x+13,y+16),(x+5,y+16),(x,y+11)],'Y')
    c.rect(x+5,y+5,7,6,'W')
    c.rect(x+14,y+6,19,5,'Y');c.rect(x+26,y+11,4,5,'Y');c.rect(x+19,y+11,4,4,'Y')


def frame_need(f,n):
    t=f/n;c=Canvas()
    # A key is required to open a locked door; no optional desire is suggested.
    draw_person(c,17,29,shirt='B',shirt_sh='b',hair='h',expr='puzzled')
    c.rect(48,9,27,65,'T');c.rect(51,12,21,59,'t')
    c.rect(55,37,12,13,'Y');c.rect(58,31,6,8,'n');c.rect(59,42,3,5,'K')
    thought(c,3,1,41,26)
    key(c,7,5)
    if .2<t<.8:
        poly(c,[(37,40),(44,40),(44,35),(50,44),(44,53),(44,48),(37,48)],'O')
    c.outline();return c


CORE_CAUSALITY={
 'because':(frame_because,'Rain causes a person to open an umbrella; an arrow explicitly links cause and consequence.'),
 'why':(frame_why,'The umbrella is the visible consequence, while a question mark replaces its unknown cause.'),
 'but':(frame_but,'A character plans to play outside, but rain interrupts the intended action.'),
 'need':(frame_need,'A locked door prevents progress; the missing key is an essential prerequisite for opening it.'),
}
