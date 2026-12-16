"""Individual spatial movement and containment concepts. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_inside(f,n):
    c=Canvas();t=f/n
    # An open box reveals a teddy bear already contained within it.
    poly(c,[(9,35),(40,21),(71,35),(40,50)],'H')
    poly(c,[(9,35),(40,50),(40,74),(9,59)],'T')
    poly(c,[(40,50),(71,35),(71,59),(40,74)],'t')
    c.rect(23,16,10,10,'T');c.rect(47,16,10,10,'T')
    poly(c,[(25,23),(33,18),(47,18),(55,23),(58,36),(49,45),(31,45),(22,36)],'T')
    c.rect(30,27,5,5,'K');c.rect(45,27,5,5,'K');c.rect(33,34,14,9,'L');c.rect(38,34,5,4,'H')
    poly(c,[(9,35),(40,50),(40,74),(9,59)],'T')
    poly(c,[(40,50),(71,35),(71,59),(40,74)],'t')
    d=round(2*sin(t*2*pi));line(c,[(5,31-d),(5,63),(40,79-d),(75,63),(75,31-d)],'O',2)
    c.outline();return c


def frame_onto(f,n):
    c=Canvas();t=f/n
    # A ball moves upward and lands onto a raised platform.
    c.rect(36,47,38,8,'T');c.rect(40,55,6,18,'H');c.rect(65,55,6,18,'H')
    p=min(1,t*1.5);x=14+round(41*p);y=63-round(24*p+30*sin(pi*p))
    poly(c,[(x-8,y),(x-5,y-7),(x+5,y-7),(x+8,y),(x+5,y+7),(x-5,y+7)],'R');c.rect(x-4,y-4,4,3,'M')
    line(c,[(14,49),(19,35),(28,27),(38,27)],'O',2);poly(c,[(34,22),(43,27),(34,32)],'O')
    c.outline();return c


def frame_within(f,n):
    c=Canvas();t=f/n
    # A ball travels within the marked boundaries of a playing area.
    c.rect(8,8,64,64,'G');c.rect(13,13,54,54,'g');line(c,[(15,40),(65,40)],'W',2)
    for x,y in ((13,13),(61,13),(13,61),(61,61)):c.rect(x,y,6,6,'W')
    x=40+round(17*cos(t*2*pi));y=40+round(17*sin(t*2*pi))
    poly(c,[(x-7,y),(x-4,y-6),(x+4,y-6),(x+7,y),(x+4,y+6),(x-4,y+6)],'Y');c.rect(x-3,y-3,4,3,'L')
    line(c,[(5,5),(75,5),(75,75),(5,75),(5,5)],'O',2)
    c.outline();return c


def frame_apart(f,n):
    c=Canvas();t=f/n
    # Two initially adjacent puzzle pieces move away from one another.
    d=round(13*min(1,t*1.7));x=18-d
    poly(c,[(x,24),(x+19,24),(x+19,32),(x+25,32),(x+28,40),(x+25,48),(x+19,48),(x+19,56),(x,56)],'B')
    x=37+d;poly(c,[(x,24),(x+19,24),(x+19,56),(x,56),(x,48),(x+6,48),(x+9,40),(x+6,32),(x,32)],'G')
    if t>.35:
        line(c,[(31,65),(11,65)],'O',3);poly(c,[(7,65),(16,60),(16,70)],'O')
        line(c,[(49,65),(69,65)],'O',3);poly(c,[(73,65),(64,60),(64,70)],'O')
    c.outline();return c


def frame_front(f,n):
    c=Canvas();t=f/n
    # Front-facing bus: windshield, driver and headlights identify the front surface.
    poly(c,[(16,9),(64,9),(70,17),(70,65),(10,65),(10,17)],'Y')
    c.rect(16,18,48,25,'C');c.rect(39,18,3,25,'B')
    c.rect(46,25,10,10,'S');c.rect(46,25,10,3,'H');c.rect(44,35,14,8,'G')
    c.rect(13,65,11,8,'D');c.rect(56,65,11,8,'D');c.rect(28,48,24,9,'D')
    col='W' if t>.4 else 'N';c.rect(14,49,10,8,col);c.rect(56,49,10,8,col)
    c.rect(10,60,60,5,'N');c.outline();return c


def frame_forward(f,n):
    c=Canvas();t=f/n
    # Side view of a moving scooter, with its direction clearly indicated.
    c.rect(4,69,72,5,'N');x=15+round(26*t)
    for dx in (-8,17):
        poly(c,[(x+dx+round(7*cos(i*pi/8)),62+round(7*sin(i*pi/8))) for i in range(16)],'D');c.rect(x+dx-2,60,5,5,'N')
    line(c,[(x-8,57),(x+17,57),(x+12,27),(x+22,27)],'B',4)
    c.rect(x-4,12,12,12,'S');c.rect(x-5,10,14,5,'R');c.rect(x-5,24,14,17,'G');line(c,[(x+6,27),(x+17,27)],'S',4)
    line(c,[(x,41),(x-3,56)],'D',5);line(c,[(x+4,41),(x+8,56)],'D',5)
    line(c,[(43,8),(66,8)],'O',3);poly(c,[(65,3),(74,8),(65,13)],'O')
    c.outline();return c


def frame_backwards(f,n):
    c=Canvas();t=f/n
    # A car points right while reversing toward the left.
    c.rect(4,65,72,6,'N');x=31-round(24*t)
    poly(c,[(x,39),(x+9,27),(x+28,27),(x+40,39),(x+43,39),(x+43,54),(x,54)],'R')
    c.rect(x+12,30,15,9,'C');c.rect(x+4,50,12,12,'K');c.rect(x+28,50,12,12,'K');c.rect(x+7,53,6,6,'N');c.rect(x+31,53,6,6,'N')
    c.rect(x,41,4,5,'W');c.rect(x+39,41,4,5,'Y')
    line(c,[(61,14),(19,14)],'O',4);poly(c,[(9,14),(22,6),(22,22)],'O')
    c.outline();return c


def frame_straight(f,n):
    c=Canvas();t=f/n
    # A pencil draws one straight line along a ruler.
    c.rect(7,11,66,62,'W');c.rect(12,46,57,15,'Y')
    for x in range(15,68,6):c.rect(x,46,2,7 if x%2 else 4,'D')
    x=15+round(46*min(1,t*1.7));line(c,[(15,43),(x,43)],'B',3)
    poly(c,[(x,43),(x-3,32),(x+10,9),(x+17,13),(x+4,36)],'R');poly(c,[(x,43),(x-3,32),(x+4,36)],'T');c.rect(x-1,40,3,3,'K')
    c.outline();return c

SPATIAL_MOVEMENT={
 'inside':(frame_inside,'An open box reveals a teddy bear contained inside.'),
 'onto':(frame_onto,'A ball rises from a lower position and lands onto a raised platform.'),
 'within':(frame_within,'A ball moves while remaining within marked boundaries.'),
 'apart':(frame_apart,'Two matching puzzle pieces move away from one another.'),
 'front':(frame_front,'The front face of a bus is identified by its windshield, driver and headlights.'),
 'forward':(frame_forward,'A scooter travels forward in the direction it faces.'),
 'backwards':(frame_backwards,'A car reverses in the opposite direction from the way it faces.'),
 'straight':(frame_straight,'A pencil draws a straight line along a ruler.'),
}
