"""Daily activities with observable, word-specific actions."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def frame_wash(f,n):
    t=f/n;c=Canvas()
    # Running tap above two hands rubbing together over a basin.
    c.rect(12,5,10,26,'n');c.rect(12,5,33,8,'N');c.rect(37,12,8,11,'N')
    c.rect(15,1,5,5,'B');c.rect(10,1,15,3,'b')
    for i in range(5):
        y=25+((i*7+round(t*28))%29)
        c.rect(38,y,3,5,'C')
    poly(c,[(3,56),(77,56),(69,70),(59,76),(21,76),(10,70)],'W')
    line(c,[(5,56),(75,56)],'n',3)
    shift=round(4*sin(t*4*pi))
    poly(c,[(4,36),(17,34),(37+shift,43),(48+shift,46),(48+shift,53),(36+shift,55),(15,48),(4,47)],'S')
    poly(c,[(76,31),(65,31),(43-shift,38),(33-shift,42),(32-shift,49),(39-shift,51),(58,45),(76,42)],'E')
    for x,y in ((28,35),(48,31),(55,50),(23,52),(43,53)):
        d=round(2*sin(t*6*pi+x))
        c.rect(x,y+d,5,5,'W');c.rect(x+1,y+d+1,2,2,'C')
    c.outline();return c


def frame_clean(f,n):
    t=f/n;c=Canvas()
    c.rect(5,32,70,37,'T');c.rect(5,64,70,6,'t')
    stains=[(13,42),(23,51),(37,40),(49,53),(62,42)]
    p=progress(t,.1,.76);x=round(5+51*p)
    for sx,sy in stains:
        if t<.1 or sx>x+10:
            poly(c,[(sx-3,sy),(sx,sy-3),(sx+5,sy-1),(sx+4,sy+5),(sx-4,sy+4)],'h')
    poly(c,[(x,44),(x+15,42),(x+20,50),(x+16,57),(x,58)],'B')
    poly(c,[(x+3,45),(x+14,43),(x+18,36),(x+13,29),(x+7,27),(x+2,37)],'S')
    line(c,[(x+11,31),(x+16,17)],'S',9)
    if t>.7:
        for sx,sy in ((15,44),(35,53),(61,39)):
            line(c,[(sx-4,sy),(sx+4,sy)],'Y',2);line(c,[(sx,sy-4),(sx,sy+4)],'Y',2)
    c.outline();return c


def frame_play(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.2,.77);x=round(39+23*p);y=round(61-20*4*p*(1-p))
    kick=round(12*max(0,1-abs(t-.22)*7))
    actor(c,22,50,((5,10),(6+kick,21-kick//2),(-3,10),(-5,22)),((-6,-3),(-9,3),(8,-5),(11,-1)),shirt='G',shadow='g')
    poly(c,[(x-5,y-7),(x+5,y-7),(x+8,y-2),(x+8,y+5),(x+3,y+8),(x-5,y+7),(x-8,y+1),(x-8,y-3)],'R')
    poly(c,[(x-6,y-5),(x-1,y-7),(x+6,y+5),(x+3,y+8)],'Y')
    c.rect(x-4,y-4,3,3,'W')
    c.outline();return c


def frame_work(f,n):
    t=f/n;c=Canvas()
    actor(c,19,49,((14,4),(20,22),(11,4),(15,22)),((-5,-3),(-7,1),(14,-7),(23,-5+round(2*sin(t*10*pi)))),shirt='P',shadow='p')
    c.rect(4,51,17,5,'t');c.rect(6,56,4,16,'T');c.rect(4,36,4,16,'T')
    c.rect(33,47,43,5,'T');c.rect(36,52,5,22,'t');c.rect(69,52,5,22,'t')
    poly(c,[(44,20),(70,20),(66,41),(40,41)],'K')
    poly(c,[(46,23),(66,23),(63,37),(43,37)],'C')
    poly(c,[(40,41),(66,41),(72,45),(34,45)],'N')
    for i in range(3):
        if t>=i*.22:c.rect(48,26+i*4,11-i,1,'b')
    c.rect(58,54,10,10,'W');c.rect(68,56,4,5,'N')
    c.outline();return c


ACTION_DAILY={
 'wash':(frame_wash,'Running water and soap suds surround two hands rubbing together over a basin.'),
 'clean':(frame_clean,'A hand wipes a dirty surface, removing stains and leaving it sparkling.'),
 'play':(frame_play,'A character kicks a colourful ball during a recreational game.'),
 'work':(frame_work,'A seated person works at a computer desk, typing as the screen fills.'),
}
