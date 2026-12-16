"""Individual frequency, duration and routine concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from math import sin,pi,cos


def frame_frequently(f,n):
    c=Canvas();t=f/n
    # Numerous visits are recorded across a representative sequence of calendar days.
    c.rect(6,7,68,65,'W');c.rect(6,7,68,10,'B');c.rect(17,4,4,10,'D');c.rect(58,4,4,10,'D');visits=(0,1,3,4,5,7,8,10,11,12)
    for i in range(14):
        x=9+i%7*9;y=22+i//7*19;c.rect(x,y,7,16,'N');
        if i in visits:
            line(c,[(x+1,y+8),(x+3,y+11),(x+6,y+4)],'G',2)
    k=min(13,int(t*14));c.rect(9+k%7*9,39+k//7*19,7,2,'O');c.outline();return c


def frame_rarely(f,n):
    c=Canvas();t=f/n
    # A long observation timeline contains only two isolated occurrences.
    c.rect(6,8,68,62,'L');c.rect(10,48,60,3,'D');
    for i in range(12):
        x=10+i*5;c.rect(x,51,2,6,'N')
        if i in (2,10):c.rect(x,26,3,22,'P');c.rect(x-1,22,5,5,'M')
    x=10+round(55*t);c.rect(x,60,3,7,'O');c.outline();return c


def frame_regular(f,n):
    c=Canvas();t=f/n
    # Equally spaced metronome beats establish a regular repeating pattern.
    poly(c,[(12,68),(23,19),(37,19),(48,68)],'T');c.rect(26,27,8,33,'D');a=.65*sin(t*4*pi);x=30+round(22*sin(a));y=55-round(22*cos(a));line(c,[(30,55),(x,y)],'N',3);c.rect(x-3,y-3,7,6,'Y');c.rect(9,68,42,5,'H');
    for y in (17,30,43,56):c.rect(56,y,15,4,'B')
    i=min(3,int(t*4));c.rect(53,15+i*13,3,8,'O');c.outline();return c


def frame_regularly(f,n):
    c=Canvas();t=f/n
    # A plant is watered at equal three-day intervals marked on a calendar strip.
    c.rect(5,6,70,25,'W');c.rect(5,6,70,6,'G')
    for i in range(9):
        x=7+i*7;c.rect(x,16,6,11,'N');
        if i%3==0:c.rect(x+1,19,4,5,'B')
    k=min(2,int(t*3));c.rect(7+k*21,29,6,3,'Y');poly(c,[(49,56),(72,56),(68,72),(53,72)],'T');line(c,[(60,56),(60,35)],'g',3);poly(c,[(60,49),(48,41),(46,46),(54,53)],'G');poly(c,[(60,43),(68,34),(74,38),(69,46)],'G');c.rect(9,42,23,22,'C');line(c,[(9,46),(5,46),(5,60),(9,60)],'B',3);poly(c,[(31,46),(45,39),(48,43),(32,53)],'C')
    for i in range(3):y=46+int((t*15+i*5)%9);c.rect(49+i*3,y,2,3,'B')
    c.outline();return c


def frame_routine(f,n):
    c=Canvas();t=f/n
    # Three repeated morning tasks: alarm, toothbrushing and breakfast.
    c.rect(5,5,70,69,'L');clock(c,19,24,7,0,13);c.rect(42,12,22,28,'C');c.rect(47,17,12,18,'W');line(c,[(40,36),(66,16)],'B',4);c.rect(62,12,9,7,'W');c.rect(18,53,24,11,'W');poly(c,[(16,50),(20,46),(40,46),(45,50),(41,61),(19,61)],'T');c.rect(49,48,12,17,'B');c.rect(61,51,5,9,'C');line(c,[(14,43),(8,43),(8,34)],'N',2);line(c,[(34,16),(40,16)],'N',2);line(c,[(65,42),(65,47)],'N',2);i=min(2,int(t*3));x,y=((8,39),(48,40),(23,69))[i];c.rect(x,y,15,3,'Y');c.outline();return c


def frame_schedule(f,n):
    c=Canvas();t=f/n
    # A timetable aligns three different scheduled activities with fixed clock times.
    c.rect(5,5,70,69,'W');c.rect(5,5,70,8,'B')
    for i,h in enumerate((8,11,15)):
        y=24+i*20;clock(c,17,y,h,0,9);c.rect(29,y-8,43,16,'N');c.rect(32,y-5,28,3,('G','P','B')[i]);c.rect(32,y+2,20,2,'W')
    i=min(2,int(t*3));c.rect(66,19+i*20,5,10,'Y');c.outline();return c


def frame_continuous(f,n):
    c=Canvas();t=f/n
    # An unbroken conveyor belt carries objects continuously around a closed loop.
    c.rect(6,21,68,39,'D');c.rect(9,25,62,31,'N');c.rect(14,32,52,17,'W');
    for x in (13,67):
        poly(c,[(x+round(7*cos(a*pi/12)),40+round(7*sin(a*pi/12))) for a in range(24)],'D');a=t*4*pi;line(c,[(x,40),(x+round(5*cos(a)),40+round(5*sin(a)))],'Y',2)
    for i in range(4):
        x=10+int((t*56+i*14)%56);c.rect(x,12,9,10,'R');c.rect(x+3,12,3,10,'Y')
    c.rect(14,60,5,10,'D');c.rect(61,60,5,10,'D');c.outline();return c


def frame_forever(f,n):
    c=Canvas();t=f/n
    # An infinity-shaped path has no endpoint; a marker travels repeatedly around it.
    pts=[]
    for i in range(81):
        a=i*pi/40;pts.append((40+round(29*sin(a)),40+round(22*sin(a)*cos(a))))
    line(c,pts,'B',8);a=t*2*pi;x=40+round(29*sin(a));y=40+round(22*sin(a)*cos(a));c.rect(x-4,y-4,9,9,'Y');c.rect(x-2,y-2,4,4,'W');c.outline();return c

TIME_FREQUENCY={
 'frequently':(frame_frequently,'Many occurrences are recorded across a representative fortnight.'),
 'rarely':(frame_rarely,'Only two isolated occurrences appear on a long observation timeline.'),
 'regular':(frame_regular,'A metronome and evenly spaced marks illustrate a regular beat.'),
 'regularly':(frame_regularly,'Plant watering occurs at equal intervals on a calendar strip.'),
 'routine':(frame_routine,'An alarm, toothbrushing and breakfast illustrate a repeated morning routine.'),
 'schedule':(frame_schedule,'A timetable aligns different planned activities with specific clock times.'),
 'continuous':(frame_continuous,'An unbroken conveyor belt carries objects around a continuously moving loop.'),
 'forever':(frame_forever,'A marker travels along an infinity-shaped path without an endpoint.'),
}
