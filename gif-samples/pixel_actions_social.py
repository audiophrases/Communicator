"""Social and temporal actions: waiting, meeting and visiting."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,cos,pi


def clock(c,x,y,r,t):
    poly(c,[(x-r//2,y-r),(x+r//2,y-r),(x+r,y-r//2),(x+r,y+r//2),(x+r//2,y+r),(x-r//2,y+r),(x-r,y+r//2),(x-r,y-r//2)],'W')
    for dx,dy in ((0,-r+3),(r-3,0),(0,r-3),(-r+3,0)):
        c.rect(x+dx-1,y+dy-1,3,3,'n')
    line(c,[(x,y),(x-5,y-4)],'K',2)
    a=t*2*pi-pi/2
    line(c,[(x,y),(round(x+(r-5)*cos(a)),round(y+(r-5)*sin(a)))],'B',2)
    c.rect(x-1,y-1,3,3,'K')


def frame_wait(f,n):
    t=f/n;c=Canvas()
    draw_person(c,22,25,shirt='P',shirt_sh='p',hair='H',expr='neutral')
    clock(c,57,23,17,t)
    c.rect(43,54,30,5,'T');c.rect(47,59,4,14,'t');c.rect(65,59,4,14,'t')
    c.rect(5,74,70,3,'n')
    # The person stays in place while time passes; three small progress dots appear.
    for i in range(3):
        c.rect(48+i*9,43,5,4,'G' if t>(i+1)/4 else 'N')
    c.outline();return c


def frame_meet(f,n):
    t=f/n;c=Canvas()
    p=progress(t,.07,.63);a=round(14+12*p);b=round(66-12*p)
    draw_person(c,a,28,shirt='G',shirt_sh='g',hair='H',expr='happy')
    draw_person(c,b,28,shirt='P',shirt_sh='p',hair='A',girl=True,expr='happy')
    c.rect(4,73,72,3,'n')
    if t<.63:
        poly(c,[(8,10),(8,15),(23,15),(23,19),(31,12),(23,5),(23,10)],'O')
        poly(c,[(72,10),(72,15),(57,15),(57,19),(49,12),(57,5),(57,10)],'O')
    else:
        line(c,[(a+7,45),(a+10,49),(39,47)],'S',5)
        line(c,[(b-7,45),(b-10,49),(41,47)],'E',5)
        for xx in (30,46):line(c,[(xx,17),(xx+4,10)],'Y',2)
    c.outline();return c


def frame_visit(f,n):
    t=f/n;c=Canvas()
    # The house sits behind the resident, with the doorway facing the approaching visitor.
    c.rect(43,25,33,48,'T');poly(c,[(38,25),(59,8),(78,25)],'R')
    c.rect(61,30,11,12,'C');c.rect(65,30,2,12,'W');c.rect(61,35,11,2,'W')
    c.rect(45,34,13,39,'t')
    p=progress(t,.08,.58);x=round(13+15*p)
    draw_person(c,x,28,shirt='B',shirt_sh='b',hair='H',expr='happy')
    if t>.58:
        c.rect(45,34,13,39,'n')
        draw_person(c,56,28,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
        line(c,[(x+7,45),(x+10,49),(39,45)],'S',5)
        line(c,[(49,45),(45,42),(41,45)],'E',5)
        for xx in (33,42):line(c,[(xx,17),(xx+3,12)],'Y',2)
    else:
        poly(c,[(5,10),(5,15),(23,15),(23,19),(31,12),(23,5),(23,10)],'O')
    c.rect(4,74,72,3,'n')
    c.outline();return c


ACTION_SOCIAL={
 'wait':(frame_wait,'A person remains stationary beside a bench while a clock advances.'),
 'meet':(frame_meet,'Two people approach one another and greet each other.'),
 'visit':(frame_visit,'A person walks to another person’s house and is greeted at the open door.'),
}
