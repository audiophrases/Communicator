"""Core action, creation, knowledge and state concepts."""
from generate_pixel_direct import Canvas, draw_portrait, draw_person
from pixel_core_actions import poly, line
from pixel_core_movement import progress
from pixel_core_needs import thought
from pixel_core_mental import tick


def pencil(c,x,y):
    poly(c,[(x,y),(x+5,y-5),(x+23,y+13),(x+18,y+18)],'Y')
    poly(c,[(x+18,y+18),(x+23,y+13),(x+25,y+20)],'T')
    c.rect(x+23,y+18,2,2,'K')


def frame_do(f,n):
    t=f/n;c=Canvas()
    draw_person(c,17,26,shirt='G',shirt_sh='g',hair='H',expr='happy')
    # Completing a sequence of tasks instead of creating an object.
    c.rect(36,7,37,63,'T');c.rect(39,10,31,57,'W');c.rect(46,4,17,7,'n')
    for i,y in enumerate((19,36,53)):
        c.rect(43,y,10,10,'n');c.rect(45,y+2,6,6,'W')
        c.rect(57,y+3,9,3,'N')
        if t>=.22+i*.20:
            line(c,[(44,y+4),(47,y+7),(53,y)],'g',3)
    hy=round(24+34*progress(t,.18,.78))
    line(c,[(23,46),(29,hy),(39,hy)],'s',6)
    line(c,[(23,46),(29,hy),(39,hy)],'S',4)
    c.outline();return c


def block(c,x,y,col,shadow):
    poly(c,[(x,y+4),(x+13,y),(x+26,y+4),(x+26,y+14),(x+13,y+18),(x,y+14)],col)
    poly(c,[(x+13,y+8),(x+26,y+4),(x+26,y+14),(x+13,y+18)],shadow)
    line(c,[(x,y+4),(x+13,y+8),(x+26,y+4)],'K',1)


def frame_make(f,n):
    t=f/n;c=Canvas()
    draw_person(c,16,24,shirt='B',shirt_sh='b',hair='A',girl=True,expr='happy')
    c.rect(35,67,40,4,'T')
    block(c,43,48,'R','r')
    if t<.24:
        bx,by=31,28
    elif t<.52:
        p=progress(t,.24,.52);bx,by=round(31+12*p),round(28+4*p)
    else:
        bx,by=43,32
    block(c,bx,by,'B','b')
    if t<.52:
        line(c,[(23,44),(28,by+9),(bx+3,by+9)],'s',6)
        line(c,[(23,44),(28,by+9),(bx+3,by+9)],'S',4)
    if t>=.52:
        p=progress(t,.52,.78);x=round(28+15*p);y=round(12+4*p)
        block(c,x,y,'Y','o')
        if t<.78:
            line(c,[(22,44),(28,y+9),(x+2,y+9)],'S',5)
    if t>=.82:
        for x,y in [(38,8),(70,13),(72,32)]:
            c.rect(x,y,5,1,'Y');c.rect(x+2,y-2,1,5,'Y')
    c.outline();return c


def frame_know(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,26,shirt='P',shirt_sh='p',hair='h',expr='happy')
    # A stable known fact (2 + 2 = 4) is already present, without a discovery sequence.
    thought(c,42,3,36,34)
    # Four counted squares and a permanent check, no rotating gears or puzzle.
    for x,y in [(48,10),(56,10),(48,18),(56,18)]:c.rect(x,y,6,6,'B')
    line(c,[(63,20),(66,23),(73,13)],'g',3)
    if .25<=t<.75:
        c.rect(65,29,5,1,'Y');c.rect(67,27,1,5,'Y')
    c.outline();return c


def frame_be(f,n):
    t=f/n;c=Canvas()
    # One person is identified with a state/role in a stable equality construction.
    draw_person(c,15,23,shirt='B',shirt_sh='b',hair='h',expr='happy')
    c.rect(29,38,12,3,'n');c.rect(29,45,12,3,'n')
    # Same person in a chef's hat: identification rather than movement or possession.
    draw_person(c,60,23,shirt='W',shirt_sh='N',hair='h',expr='happy')
    poly(c,[(48,22),(48,16),(44,13),(45,8),(50,5),(55,7),(59,3),(64,3),(68,7),(73,6),(77,10),(76,15),(71,18),(71,22)],'W')
    c.rect(48,22,23,4,'N')
    if .25<=t<.75:
        c.rect(29,38,12,3,'G');c.rect(29,45,12,3,'G')
    c.outline();return c


CORE_STATES={
    'do':(frame_do,'A person completes three successive tasks on a checklist, with each task checked off in order.'),
    'make':(frame_make,'A person assembles separate blocks into a new tower, with a clearly visible finished result.'),
    'know':(frame_know,'A person has a stable correct fact in a thought bubble, with a check mark and no discovery process.'),
    'be':(frame_be,'The same person is identified with a role through an equality sign and a chef identity.'),
}
