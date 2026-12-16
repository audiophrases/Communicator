"""Individual actions representing progress, development and completion. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_begin(f,n):
    c=Canvas();t=f/n
    # A runner moves away from a clearly marked starting line.
    c.rect(5,48,70,26,'T');c.rect(18,48,5,26,'W');line(c,[(5,69),(75,69)],'W',1);x=14+round(24*min(1,t*1.5));a=t*4*pi;d=round(8*sin(a));c.rect(x-5,10,15,16,'S');c.rect(x-5,10,15,4,'H');c.rect(x+5,16,3,3,'K');line(c,[(x,27),(x+8,43)],'B',12);line(c,[(x+6,42),(x-2+d,53),(x-10+d,64)],'D',6);line(c,[(x+6,42),(x+14-d,54),(x+22-d,62)],'D',6);line(c,[(x+2,29),(x-6-d//2,40),(x-13-d//2,37)],'S',5);line(c,[(x+2,29),(x+12+d//2,34),(x+19+d//2,27)],'S',5);c.outline();return c


def frame_continue(f,n):
    c=Canvas();t=f/n
    # A pencil resumes an unfinished dotted path and extends it as a solid line.
    c.rect(5,8,70,64,'W');c.rect(9,12,62,3,'N');c.rect(9,64,62,3,'N');pts=[(x,40+round(8*sin((x-8)*.13))) for x in range(10,69)];line(c,pts[:20],'B',4)
    for i in range(22,len(pts),5):x,y=pts[i];c.rect(x,y,2,2,'N')
    end=20+round(32*min(1,t*1.3));line(c,pts[19:end],'B',4);x,y=pts[end-1];line(c,[(x+2,y-3),(min(72,x+17),y-23)],'Y',6);poly(c,[(x-2,y+2),(x+1,y-6),(x+7,y-1)],'T');c.outline();return c


def frame_finish(f,n):
    c=Canvas();t=f/n
    # The final piece completes an otherwise almost finished jigsaw puzzle.
    c.rect(8,14,64,58,'N');c.rect(11,17,58,52,'W');c.rect(15,21,24,22,'B');c.rect(41,21,24,22,'G');c.rect(15,45,24,20,'Y');c.rect(41,45,24,20,'D');c.rect(33,28,12,8,'B');c.rect(33,51,12,8,'Y');c.rect(23,37,8,12,'Y');c.rect(49,37,8,12,'G');d=round(23*(1-min(1,t*1.5)));c.rect(41,45-d,24,20,'P');c.rect(33,51-d,12,8,'P');c.rect(49,37-d,8,12,'P')
    if t>.7:line(c,[(27,9),(33,15),(44,4)],'G',3)
    c.outline();return c


def frame_achieve(f,n):
    c=Canvas();t=f/n
    # A climber reaches a flag at the top of a steep mountain.
    poly(c,[(5,74),(39,10),(75,74)],'N');poly(c,[(39,10),(75,74),(50,74)],'D');poly(c,[(28,30),(39,10),(50,30)],'W');line(c,[(39,13),(39,2)],'H',2);poly(c,[(41,3),(57,3),(53,8),(57,13),(41,13)],'R');u=min(1,t*1.3);x=round(13+23*u);y=round(56-36*u);c.rect(x-5,y-7,10,10,'S');c.rect(x-5,y-7,10,3,'H');c.rect(x-6,y+3,12,15,'O');line(c,[(x-3,y+17),(x-8,y+24)],'D',4);line(c,[(x+3,y+17),(x+7,y+24)],'D',4);line(c,[(x+4,y+6),(x+10,y-2)],'S',4);c.outline();return c


def frame_succeed(f,n):
    c=Canvas();t=f/n
    # The final target is hit, establishing a successful outcome.
    for r,col in ((31,'D'),(28,'W'),(22,'R'),(16,'W'),(10,'R'),(5,'Y')):poly(c,[(40+round(r*cos(a*pi/24)),40+round(r*sin(a*pi/24))) for a in range(48)],col)
    u=min(1,t*1.5);x=round(12+28*u);y=round(66-26*u);line(c,[(x-14,y+14),(x,y)],'H',3);poly(c,[(x,y),(x-9,y+2),(x-2,y+9)],'D');poly(c,[(x-14,y+14),(x-20,y+10),(x-20,y+20),(x-10,y+20)],'B')
    if t>.7:line(c,[(53,12),(59,18),(73,5)],'G',4)
    c.outline();return c


def frame_fail(f,n):
    c=Canvas();t=f/n
    # An attempted jump falls short of a marked landing platform.
    c.rect(5,53,24,20,'T');c.rect(53,53,22,20,'T');c.rect(5,53,24,4,'G');c.rect(53,53,22,4,'G');u=min(1,t*1.4);x=round(19+23*u);y=round(40-21*sin(u*pi)+16*u);c.rect(x-5,y-8,11,11,'E');c.rect(x-5,y-8,11,3,'h');c.rect(x-6,y+3,13,12,'B');line(c,[(x-2,y+14),(x-7,y+21)],'D',4);line(c,[(x+3,y+14),(x+7,y+20)],'D',4);line(c,[(x-4,y+5),(x-10,y-1)],'E',3);line(c,[(x+5,y+5),(x+12,y-1)],'E',3)
    if t>.7:line(c,[(58,14),(70,26)],'R',3);line(c,[(70,14),(58,26)],'R',3)
    c.outline();return c


def frame_improve(f,n):
    c=Canvas();t=f/n
    # Repeated attempts show the same drawn shape becoming progressively more accurate.
    c.rect(5,10,70,60,'W');c.rect(8,13,64,5,'B');c.rect(27,22,2,40,'N');c.rect(51,22,2,40,'N');line(c,[(9,42),(13,29),(21,33),(24,49),(15,52),(9,42)],'D',2);line(c,[(32,40),(35,30),(44,31),(49,40),(44,50),(35,49),(32,40)],'D',2);r=10;line(c,[(63+round(r*cos(a*pi/16)),40+round(r*sin(a*pi/16))) for a in range(33)],'G',2);x=14+round(48*min(1,t*1.5));c.rect(x-5,59,11,4,'O');c.outline();return c


def frame_develop(f,n):
    c=Canvas();t=f/n
    # A simple prototype evolves through increasingly complete construction stages.
    for i,x in enumerate((6,29,52)):
        c.rect(x,15,22,45,'N');c.rect(x+2,17,18,41,'W');c.rect(x+5,40,12,15,'T');c.rect(x+7,42,8,8,'H')
        if i>=1:poly(c,[(x+3,40),(x+11,28),(x+19,40)],'R')
        if i==2:c.rect(x+6,42,4,5,'C');c.rect(x+12,42,4,5,'C');c.rect(x+5,24,4,9,'H')
    x=9+round(46*min(1,t*1.5));poly(c,[(x,64),(x+12,64),(x+12,60),(x+19,68),(x+12,76),(x+12,72),(x,72)],'O');c.outline();return c

ACTIONS_PROGRESS_REMAINING={
 'begin':(frame_begin,'A runner takes the first steps away from a marked starting line.'),
 'continue':(frame_continue,'A pencil resumes and extends an unfinished path.'),
 'finish':(frame_finish,'The last missing jigsaw piece completes a puzzle.'),
 'achieve':(frame_achieve,'A climber reaches the summit and its goal flag.'),
 'succeed':(frame_succeed,'An arrow successfully reaches the center of a target.'),
 'fail':(frame_fail,'An attempted jump falls short of its intended landing platform.'),
 'improve':(frame_improve,'Successive drawings of a circle become progressively more accurate.'),
 'develop':(frame_develop,'A construction prototype evolves through increasingly complete stages.'),
}
