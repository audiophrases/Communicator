"""Individually authored scenes for strength, speed, reliability and success."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_powerful(f,n):
    c=Canvas();t=f/n
    # A hydraulic lifting machine raises a massive concrete block.
    c.rect(6,66,68,8,'D');c.rect(25,42,30,24,'B');c.rect(30,46,20,20,'b')
    d=round(17*min(1,t*1.7));c.rect(35,42-d,10,d+7,'N');c.rect(13,35-d,54,8,'O')
    poly(c,[(10,15-d//2),(59,15-d//2),(70,23-d),(70,35-d),(10,35-d)],'n')
    line(c,[(17,20-d//2),(57,20-d//2)],'N',3)
    line(c,[(7,59),(7,34)],'G',3);poly(c,[(2,39),(12,39),(7,29)],'G')
    c.outline();return c


def frame_weak(f,n):
    c=Canvas();t=f/n
    # A low-charge battery cannot keep a small fan rotating normally.
    c.rect(7,25,24,44,'N');c.rect(14,19,10,6,'D');c.rect(11,29,16,36,'W');c.rect(11,58,16,7,'R')
    line(c,[(19,69),(19,74),(60,74),(60,64)],'D',2)
    c.rect(51,60,18,6,'B');c.rect(57,42,6,18,'B')
    a=sin(t*2*pi)*.3
    for i in range(3):
        q=a+i*2*pi/3; x=60+round(13*cos(q));y=29+round(13*sin(q))
        poly(c,[(60,29),(x-5,y-4),(x+3,y-5),(x+5,y+3)],'C')
    c.rect(56,25,9,9,'D');c.outline();return c


def frame_strongly(f,n):
    c=Canvas();t=f/n
    # A hand firmly squeezes a sponge; water is forced out by compression.
    d=round(6*min(1,t*2));poly(c,[(20+d,25),(60-d,25),(64-d,54),(16+d,54)],'Y')
    for x,y in ((28,32),(41,30),(48,43),(30,46)):c.rect(x,y,4,4,'y')
    poly(c,[(4,10),(19+d,10),(29+d,22),(27+d,34),(21+d,38),(11,32),(4,24)],'S')
    poly(c,[(76,10),(61-d,10),(51-d,22),(53-d,34),(59-d,38),(69,32),(76,24)],'E')
    for i in range(3):
        x=24+i*16;y=58+round(12*t)
        poly(c,[(x,y),(x-3,y+5),(x,y+8),(x+3,y+5)],'C')
    c.outline();return c


def frame_quick(f,n):
    c=Canvas();t=f/n
    # A stopwatch accompanies a rapidly moving racing car.
    c.rect(4,64,72,8,'D');x=7+round(35*t)
    poly(c,[(x,48),(x+8,37),(x+23,37),(x+31,48),(x+35,48),(x+35,60),(x,60)],'R')
    c.rect(x+10,40,12,8,'C');c.rect(x+5,57,8,9,'K');c.rect(x+24,57,8,9,'K')
    for y in (42,49,56):line(c,[(3,y),(max(4,x-2),y)],'N',2)
    poly(c,[(48,8),(63,8),(70,15),(70,28),(63,35),(48,35),(41,28),(41,15)],'W');c.rect(52,4,8,5,'D')
    a=t*4*pi;line(c,[(56,21),(56+round(9*cos(a)),21+round(9*sin(a)))],'R',2)
    c.outline();return c


def frame_sudden(f,n):
    c=Canvas();t=f/n
    # A calm sky changes abruptly to a bright flash of lightning.
    poly(c,[(8,26),(13,15),(26,14),(33,8),(46,8),(54,15),(67,17),(72,28),(67,36),(13,36)],'N' if t<.4 else 'D')
    if .4<=t<.75:
        poly(c,[(39,31),(58,31),(47,47),(59,47),(31,74),(39,53),(26,53)],'Y')
        line(c,[(10,44),(4,50)],'O',2);line(c,[(68,44),(76,50)],'O',2)
    else:
        for x in (20,40,60):c.rect(x,44,2,6,'C')
    c.outline();return c


def frame_reliable(f,n):
    c=Canvas();t=f/n
    # A clock repeatedly reaches the scheduled moment and marks each day complete.
    poly(c,[(9,12),(21,5),(38,5),(49,12),(54,25),(49,38),(38,45),(21,45),(9,38),(4,25)],'B')
    poly(c,[(14,15),(24,10),(35,10),(44,16),(49,25),(44,34),(35,40),(24,40),(14,34),(9,25)],'W')
    a=t*2*pi;line(c,[(29,25),(29+round(12*sin(a)),25-round(12*cos(a)))],'D',2);line(c,[(29,25),(36,25)],'K',3)
    c.rect(9,53,62,20,'W')
    for i in range(4):
        x=12+i*15;c.rect(x,57,12,12,'N')
        if i<=int(t*4):line(c,[(x+2,62),(x+5,66),(x+10,59)],'G',2)
    c.outline();return c


def frame_successful(f,n):
    c=Canvas();t=f/n
    # A winner stands on the tallest podium and lifts a trophy.
    c.rect(4,59,23,15,'N');c.rect(27,48,26,26,'B');c.rect(53,64,23,10,'T')
    c.rect(33,24,14,13,'S');c.rect(33,24,14,4,'H');c.rect(32,37,16,11,'G')
    d=round(3*sin(t*2*pi));line(c,[(34,38),(26,25-d),(23,19-d)],'S',4);line(c,[(46,38),(55,25-d),(58,19-d)],'S',4)
    poly(c,[(29,5-d),(51,5-d),(48,16-d),(43,21-d),(37,21-d),(32,16-d)],'Y');c.rect(38,21-d,4,6,'O');c.rect(33,27-d,14,4,'Y')
    line(c,[(29,8-d),(23,8-d),(23,14-d),(32,17-d)],'O',2);line(c,[(51,8-d),(57,8-d),(57,14-d),(48,17-d)],'O',2)
    c.outline();return c


def frame_successfully(f,n):
    c=Canvas();t=f/n
    # A basketball follows its trajectory and passes cleanly through the hoop.
    c.rect(53,18,22,17,'W');c.rect(60,22,11,9,'N');c.rect(70,35,5,39,'D')
    c.rect(45,34,22,4,'R');line(c,[(46,38),(51,51),(61,51),(66,38)],'N',2);line(c,[(49,39),(61,51)],'W',1);line(c,[(63,39),(51,51)],'W',1)
    x=12+round(44*min(1,t*1.8));y=30-round(18*sin(min(1,t*1.8)*pi))+round(32*max(0,(t-.55)/.45))
    poly(c,[(x-7,y-4),(x-4,y-7),(x+4,y-7),(x+7,y-4),(x+7,y+4),(x+4,y+7),(x-4,y+7),(x-7,y+4)],'O');line(c,[(x-6,y),(x+6,y)],'o',1);line(c,[(x,y-6),(x,y+6)],'o',1)
    if t>.8:line(c,[(13,55),(20,63),(35,48)],'G',4)
    c.outline();return c

STRENGTH={
 'powerful':(frame_powerful,'A hydraulic machine raises a massive concrete block.'),
 'weak':(frame_weak,'A depleted battery supplies insufficient energy to a slowly moving fan.'),
 'strongly':(frame_strongly,'Hands apply strong pressure to a sponge and force water out.'),
 'quick':(frame_quick,'A racing car moves rapidly beside a stopwatch.'),
 'sudden':(frame_sudden,'Lightning abruptly interrupts a calm cloudy sky.'),
 'reliable':(frame_reliable,'A working clock and consistently completed daily schedule represent reliability.'),
 'successful':(frame_successful,'A winner raises a trophy on the tallest podium.'),
 'successfully':(frame_successfully,'A basketball completes its trajectory through the hoop.'),
}
