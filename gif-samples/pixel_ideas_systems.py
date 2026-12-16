"""Individually authored systems, components and functional concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_system(f,n):
    c=Canvas();t=f/n
    # A reservoir, pipes and a tap work together as a water supply system.
    c.rect(8,9,29,25,'N');c.rect(12,13,21,17,'B');c.rect(12,13,21,3,'C');line(c,[(22,34),(22,49),(55,49),(55,32),(67,32),(67,43)],'D',7);line(c,[(22,34),(22,49),(55,49),(55,32),(67,32),(67,43)],'B',3);c.rect(48,22,14,7,'T');c.rect(53,15,4,9,'H');c.rect(57,61,17,10,'N');c.rect(59,63,13,5,'C');d=round(13*t);c.rect(65,46+d,4,5,'C');x=23+round(29*t);c.rect(x,47,5,4,'W');c.outline();return c


def frame_element(f,n):
    c=Canvas();t=f/n
    # One component is removed from an assembly to identify it as an element.
    c.rect(9,39,62,7,'T');c.rect(10,46,60,25,'N');
    for i,x in enumerate((16,34,52)):
        c.rect(x,48,13,17,('B','G','P')[i]);c.rect(x+3,51,7,3,'W')
    u=min(1,t*1.35);y=20-round(10*u);c.rect(34,y,13,17,'Y');c.rect(37,y+3,7,3,'W');line(c,[(40,y+18),(40,37)],'O',2);poly(c,[(35,33),(40,39),(45,33)],'O');c.outline();return c


def frame_function(f,n):
    c=Canvas();t=f/n
    # A key operates a lock, illustrating the purpose of a particular mechanism.
    c.rect(47,11,26,62,'T');c.rect(51,31,18,22,'N');c.rect(56,36,8,7,'D');c.rect(59,42,3,7,'D');u=min(1,t*1.35);x=9+round(27*u);y=39;pts=[(x+round(10*cos(a*pi/24)),y+round(10*sin(a*pi/24))) for a in range(49)];line(c,pts,'Y',4);c.rect(x+10,y-2,20,5,'Y');c.rect(x+24,y+3,4,6,'Y');c.rect(x+17,y+3,3,4,'Y');
    if u>.85:line(c,[(52,63),(57,68),(69,57)],'G',3)
    c.outline();return c


def frame_process(f,n):
    c=Canvas();t=f/n
    # Raw material changes into a finished object through successive stages.
    for x in (6,30,54):c.rect(x,13,20,54,'L');c.rect(x,13,20,5,'N')
    poly(c,[(8,46),(12,33),(23,31),(25,48),(17,56),(9,53)],'T');c.rect(35,28,10,26,'T');c.rect(32,32,16,5,'N');c.rect(32,45,16,5,'N');poly(c,[(59,29),(69,29),(68,36),(72,45),(71,57),(57,57),(56,45),(60,36)],'B');c.rect(59,29,10,4,'b');k=min(2,int(t*3));c.rect(6+k*24,69,20,4,'G');
    for x in (26,50):poly(c,[(x,37),(x+4,40),(x,43)],'O')
    c.outline();return c


def frame_connection(f,n):
    c=Canvas();t=f/n
    # Two cable ends come together to form a continuous connection.
    u=min(1,t*1.35);d=round(10*u);line(c,[(6,25),(15,25),(15,40),(24+d,40)],'B',5);line(c,[(74,55),(65,55),(65,40),(56-d,40)],'G',5);c.rect(23+d,33,12,14,'N');c.rect(45-d,32,12,16,'D');c.rect(35+d,35,5,3,'Y');c.rect(35+d,42,5,3,'Y');
    if u>.85:line(c,[(34,18),(39,23),(49,12)],'G',4)
    c.outline();return c


def frame_contact(f,n):
    c=Canvas();t=f/n
    # Two fingertips move towards each other until they touch.
    d=round(10*min(1,t*1.35));poly(c,[(6,24),(22,24),(22,31),(29+d,35),(29+d,42),(22,45),(22,53),(6,53)],'S');poly(c,[(74,24),(58,24),(58,31),(51-d,35),(51-d,42),(58,45),(58,53),(74,53)],'E');
    if d>=9:line(c,[(40,19),(40,27)],'O',2);line(c,[(35,23),(45,23)],'O',2);line(c,[(40,50),(40,58)],'O',2)
    c.outline();return c


def frame_control(f,n):
    c=Canvas();t=f/n
    # A hand adjusts a controller and changes the level of its output.
    c.rect(8,9,27,64,'D');c.rect(12,14,19,49,'N');c.rect(20,19,3,39,'K');d=round(27*sin(t*pi));y=49-d;c.rect(13,y,17,7,'B');poly(c,[(5,y-9),(17,y-9),(22,y-4),(22,y+3),(16,y+5),(10,y+2),(5,y+2)],'S');c.rect(43,9,29,64,'W');c.rect(48,15,19,49,'N');h=9+round(d*1.1);c.rect(48,64-h,19,h,'G');c.rect(48,67,19,3,'D');c.outline();return c


def frame_supply(f,n):
    c=Canvas();t=f/n
    # A delivery replenishes a store's stock of essential goods.
    c.rect(7,12,26,60,'T');c.rect(10,16,20,52,'L');c.rect(10,32,20,4,'H');c.rect(10,49,20,4,'H');c.rect(13,20,12,12,'B');c.rect(13,37,12,12,'G');c.rect(46,45,26,16,'B');c.rect(62,34,10,12,'B');c.rect(64,37,6,6,'C');c.rect(49,60,7,7,'D');c.rect(64,60,7,7,'D');u=min(1,t*1.35);x=51-round(38*u);y=27+round(29*u);c.rect(x,y,12,12,'Y');c.rect(x+5,y,2,12,'T');line(c,[(48,22),(35,22)],'O',2);poly(c,[(36,18),(29,22),(36,26)],'O');c.outline();return c

IDEAS_SYSTEMS={
 'system':(frame_system,'A reservoir, pipes and tap work together as a water supply system.'),
 'element':(frame_element,'An individual component is highlighted in an assembly.'),
 'function':(frame_function,'A key operates a lock to demonstrate its function.'),
 'process':(frame_process,'Raw material passes through successive manufacturing stages.'),
 'connection':(frame_connection,'Two cable ends join into one continuous connection.'),
 'contact':(frame_contact,'Two fingertips approach and touch each other.'),
 'control':(frame_control,'Adjusting a controller changes the level of an output.'),
 'supply':(frame_supply,'Delivered goods replenish a store’s stock.'),
}
