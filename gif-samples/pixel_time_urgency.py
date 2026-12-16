"""Individual temporal urgency and punctuality concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from pixel_time_relative_days import digit,calendar_card
from math import sin,pi,cos


def frame_soon(f,n):
    c=Canvas();t=f/n
    # A nearly expired kitchen timer indicates an event expected shortly.
    clock(c,40,35,0,0,27);a=-.6+.5*t;line(c,[(40,35),(40+round(21*sin(a)),35-round(21*cos(a)))],'R',4);c.rect(11,66,58,7,'N');c.rect(11,66,round(58*(.8+.19*t)),7,'G');c.rect(35,5,10,5,'D');c.outline();return c


def frame_immediate(f,n):
    c=Canvas();t=f/n
    # An emergency call is answered without a waiting interval.
    c.rect(10,9,38,64,'D');c.rect(14,15,30,48,'C');c.rect(24,66,10,3,'N');poly(c,[(20,24),(26,21),(31,29),(27,34),(34,41),(39,37),(43,44),(39,50),(29,47),(20,38),(17,30)],'G');d=round(3*sin(t*4*pi));poly(c,[(61,12),(50,35),(61,35),(54,62),(73,29),(63,29),(70,12)],'Y');line(c,[(51,15+d),(48,23+d)],'O',2);line(c,[(69,53-d),(73,45-d)],'O',2);c.outline();return c


def frame_immediately(f,n):
    c=Canvas();t=f/n
    # Pressing a switch causes a lamp to light in the same moment.
    c.rect(9,43,26,26,'N');c.rect(15,49,14,14,'D');d=round(6*min(1,t*3));poly(c,[(5,20+d),(13,20+d),(13,39+d),(22,39+d),(24,45+d),(10,45+d),(5,36+d)],'S');line(c,[(35,56),(54,56),(54,46)],'D',2);c.rect(48,38,12,10,'N');poly(c,[(45,18),(63,18),(69,29),(60,39),(48,39),(39,29)],'Y' if t>.2 else 'W')
    if t>.2:
        for a in (0,pi/4,pi/2,3*pi/4,pi):line(c,[(54+round(18*cos(a)),27-round(18*sin(a))),(54+round(24*cos(a)),27-round(24*sin(a)))],'O',2)
    c.outline();return c


def frame_suddenly(f,n):
    c=Canvas();t=f/n
    # A balloon changes abruptly from intact to burst.
    if t<.45:
        poly(c,[(40+round(21*cos(a*pi/24)),32+round(25*sin(a*pi/24))) for a in range(48)],'R');c.rect(29,15,5,12,'L');poly(c,[(40,56),(35,61),(45,61)],'r');line(c,[(40,61),(35,68),(41,74)],'N',1)
    else:
        u=(t-.45)/.55;r=13+round(13*u)
        for i in range(9):
            a=i*2*pi/9;x=40+round(r*cos(a));y=34+round(r*sin(a));poly(c,[(x,y),(x+4,y-5),(x+6,y+3)],'R')
        pts=[]
        for i in range(16):
            a=i*pi/8;k=15 if i%2==0 else 6;pts.append((40+round(k*cos(a)),34+round(k*sin(a))))
        poly(c,pts,'Y');line(c,[(40,61),(35,68),(41,74)],'N',1)
    c.outline();return c


def frame_on_time(f,n):
    c=Canvas();t=f/n
    # An arrival clock agrees exactly with the scheduled appointment clock.
    c.rect(5,8,32,12,'B');c.rect(43,8,32,12,'G');clock(c,21,39,9,0,16);clock(c,59,39,9,0,16);c.rect(35,33,10,3,'D');c.rect(35,40,10,3,'D');d=round(2*sin(t*2*pi));line(c,[(28,63+d),(36,70+d),(51,56+d)],'G',5);c.outline();return c


def frame_due(f,n):
    c=Canvas();t=f/n
    # A completed assignment must reach its marked submission deadline.
    c.rect(6,14,32,49,'W');c.rect(10,19,24,5,'B');
    for y in (30,36,42,48):c.rect(11,y,22,2,'N')
    line(c,[(13,54),(18,58),(28,50)],'G',2);calendar_card(c,53,22,15,'R');d=round(3*sin(t*2*pi));poly(c,[(33+d,48),(48+d,48),(48+d,44),(56+d,52),(48+d,60),(48+d,56),(33+d,56)],'O');c.rect(52,63,22,4,'R');c.outline();return c


def frame_right_now(f,n):
    c=Canvas();t=f/n
    # A moving timeline cursor is aligned with the highlighted present instant.
    c.rect(7,40,66,6,'N');
    for x in (11,23,35,47,59,71):c.rect(x,37,2,12,'D')
    c.rect(35,31,11,24,'Y');clock(c,40,18,10,10,13);d=round(3*sin(t*2*pi));poly(c,[(35,58+d),(45,58+d),(45,54+d),(51,64+d),(45,74+d),(45,70+d),(35,70+d)],'O');c.outline();return c


def frame_moment(f,n):
    c=Canvas();t=f/n
    # One short interval is captured as a photographic snapshot.
    c.rect(8,19,64,43,'D');c.rect(15,13,16,8,'N');c.rect(15,26,11,7,'C');r=16;poly(c,[(43+round(r*cos(a*pi/24)),42+round(r*sin(a*pi/24))) for a in range(48)],'N');poly(c,[(43+round(11*cos(a*pi/24)),42+round(11*sin(a*pi/24))) for a in range(48)],'B');c.rect(38,33,5,5,'W');
    if .35<t<.6:line(c,[(61,14),(68,7)],'Y',3);line(c,[(65,18),(74,18)],'Y',3);line(c,[(58,11),(58,5)],'Y',3)
    c.outline();return c

TIME_URGENCY={
 'soon':(frame_soon,'A nearly expired timer indicates that an event is expected shortly.'),
 'immediate':(frame_immediate,'A telephone and lightning motif illustrate an immediate response.'),
 'immediately':(frame_immediately,'A switch activates a lamp without delay.'),
 'suddenly':(frame_suddenly,'An intact balloon bursts abruptly into fragments.'),
 'on time':(frame_on_time,'Actual and scheduled arrival clocks match exactly.'),
 'due':(frame_due,'An assignment is directed toward a marked submission deadline.'),
 'right now':(frame_right_now,'The present instant is highlighted on a timeline beneath a clock.'),
 'moment':(frame_moment,'A camera flash captures a single moment in time.'),
}
