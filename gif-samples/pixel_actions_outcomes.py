"""Competition outcomes: winning and losing with distinct visual consequences."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def trophy(c,x,y):
    c.rect(x+9,y+20,7,13,'Y');c.rect(x+3,y+32,19,5,'T')
    poly(c,[(x,y),(x+25,y),(x+23,y+15),(x+17,y+22),(x+8,y+22),(x+2,y+15)],'Y')
    line(c,[(x+2,y+4),(x-7,y+4),(x-5,y+14),(x+7,y+17)],'O',4)
    line(c,[(x+23,y+4),(x+32,y+4),(x+30,y+14),(x+18,y+17)],'O',4)
    c.rect(x+6,y+3,4,10,'W')


def frame_win(f,n):
    t=f/n;c=Canvas()
    draw_person(c,39,29,shirt='G',shirt_sh='g',hair='H',expr='happy')
    p=progress(t,.08,.64);y=round(29-25*p)
    # Smaller trophy raised beside the head, preserving the winner's expression.
    x=56
    c.rect(x+5,y+12,4,8,'Y');c.rect(x+1,y+19,13,4,'T')
    poly(c,[(x,y),(x+15,y),(x+14,y+9),(x+10,y+13),(x+5,y+13),(x+1,y+9)],'Y')
    line(c,[(x+1,y+2),(x-4,y+2),(x-2,y+8),(x+4,y+9)],'O',2)
    line(c,[(x+14,y+2),(x+18,y+2),(x+17,y+8),(x+11,y+9)],'O',2)
    c.rect(x+3,y+2,3,6,'W')
    line(c,[(48,47),(57,37),(63,y+20)],'E',5)
    line(c,[(30,47),(20,36),(17,round(29-12*p))],'S',5)
    c.rect(23,72,33,5,'T')
    if t>.5:
        for i,(x,yy) in enumerate(((8,9),(68,12),(12,29),(66,34))):
            dy=round(4*sin(t*4*pi+i));c.rect(x,yy+dy,4,6,('P','B','R','O')[i])
    c.outline();return c


def frame_lose(f,n):
    t=f/n;c=Canvas()
    # A runner finishes second while the competitor receives the winner's trophy.
    p=progress(t,.08,.65);x=round(8+12*p)
    draw_person(c,x,30,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    draw_person(c,60,23,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    c.rect(5,73,30,4,'N');c.rect(45,65,30,12,'T')
    for i in range(3):c.rect(38,33+i*9,4,5,'K')
    if t>.64:
        trophy(c,49,1)
        c.rect(x-5,40,11,5,'S');line(c,[(x-4,44),(x,41),(x+4,44)],'K',1)
        line(c,[(12,13),(25,26)],'R',3);line(c,[(25,13),(12,26)],'R',3)
    else:
        poly(c,[(6,10),(6,15),(24,15),(24,19),(32,12),(24,5),(24,10)],'O')
    c.outline();return c


ACTION_OUTCOMES={
 'win':(frame_win,'A smiling winner raises a trophy in celebration.'),
 'lose':(frame_lose,'A disappointed competitor finishes behind the trophy-winning opponent.'),
}
