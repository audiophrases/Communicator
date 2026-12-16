"""Individually drawn interior fixtures and household textiles. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_door(f,n):
    c=Canvas();t=f/n
    c.rect(12,5,56,70,'L');c.rect(18,9,44,66,'H');c.rect(23,14,34,61,'D')
    d=round(14*(.5+.5*sin(t*2*pi)));poly(c,[(23,14),(57-d,14+d//3),(57-d,75-d//3),(23,75)],'T');poly(c,[(27,19),(53-d,19+d//3),(53-d,43),(27,43)],'L');poly(c,[(27,49),(53-d,49),(53-d,69-d//3),(27,69)],'L');c.rect(49-d,44,5,5,'Y');c.rect(9,75,62,3,'N');c.outline();return c


def frame_window(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'T');c.rect(12,13,56,54,'D');c.rect(16,17,48,46,'C');c.rect(16,48,48,15,'G');poly(c,[(16,48),(31,31),(49,48)],'g');poly(c,[(38,48),(54,35),(64,48)],'G');c.rect(50,22,9,9,'Y')
    d=round(4*sin(t*2*pi));c.rect(19+d,24,13,4,'W');c.rect(22+d,21,6,6,'W');c.rect(38,13,5,54,'W');c.rect(12,38,56,5,'W');c.rect(5,67,70,6,'L');c.outline();return c


def frame_curtain(f,n):
    c=Canvas();t=f/n
    c.rect(18,14,44,51,'N');c.rect(22,18,36,43,'C');c.rect(38,18,4,43,'W');c.rect(22,38,36,3,'W');line(c,[(5,8),(75,8)],'H',4)
    d=round(10*(.5+.5*sin(t*2*pi)));poly(c,[(9,12),(30+d,12),(27+d,37),(31+d,70),(8,70)],'P');poly(c,[(71,12),(50-d,12),(53-d,37),(49-d,70),(72,70)],'P')
    for x in (13,20):line(c,[(x,13),(x+2,37),(x,69)],'p',3)
    for x in (60,67):line(c,[(x,13),(x-2,37),(x,69)],'p',3)
    c.rect(8,38,19+d,3,'Y');c.rect(53-d,38,19+d,3,'Y');c.outline();return c


def frame_wall(f,n):
    c=Canvas();t=f/n
    # A vertical brick partition is emphasized separately from the floor.
    poly(c,[(9,16),(53,7),(70,18),(26,27)],'L');poly(c,[(9,16),(53,7),(53,65),(9,74)],'R');poly(c,[(53,7),(70,18),(70,76),(53,65)],'r')
    for i in range(5):
        y=17+i*11;line(c,[(9,y),(53,y-9)],'L',2)
        for x in (20+(i%2)*10,42-(i%2)*10):yy=y-round((x-9)*9/44);line(c,[(x,yy),(x,yy+11)],'L',2)
    d=round(2*sin(t*2*pi));line(c,[(5-d,18),(5-d,69)],'O',2);line(c,[(5-d,18),(12,18)],'O',2);line(c,[(5-d,69),(12,69)],'O',2);c.outline();return c


def frame_floor(f,n):
    c=Canvas();t=f/n
    poly(c,[(7,19),(40,5),(73,19),(73,57),(40,75),(7,57)],'L');poly(c,[(7,19),(40,5),(40,40),(7,57)],'N');poly(c,[(40,5),(73,19),(73,57),(40,40)],'C');poly(c,[(7,57),(40,40),(73,57),(40,75)],'T')
    for i in range(1,4):line(c,[(7+round(i*33/4),57-round(i*17/4)),(40+round(i*33/4),75-round(i*18/4))],'H',1);line(c,[(40-round(i*33/4),40+round(i*17/4)),(73-round(i*33/4),57+round(i*18/4))],'H',1)
    d=round(2*sin(t*2*pi));line(c,[(40,27+d),(40,49+d)],'O',4);poly(c,[(32,45+d),(48,45+d),(40,57+d)],'O');c.outline();return c


def frame_ceiling(f,n):
    c=Canvas();t=f/n
    poly(c,[(7,24),(40,7),(73,24),(73,62),(40,74),(7,62)],'L');poly(c,[(7,24),(40,41),(40,74),(7,62)],'T');poly(c,[(40,41),(73,24),(73,62),(40,74)],'N');poly(c,[(7,24),(40,7),(73,24),(40,41)],'W');line(c,[(40,24),(40,32)],'D',2);poly(c,[(34,31),(46,31),(51,39),(29,39)],'Y')
    d=round(2*sin(t*2*pi));line(c,[(16,53+d),(16,30+d)],'O',4);poly(c,[(8,34+d),(24,34+d),(16,21+d)],'O');c.outline();return c


def frame_roof(f,n):
    c=Canvas();t=f/n
    poly(c,[(15,33),(40,21),(65,33),(65,65),(40,76),(15,65)],'T');poly(c,[(40,43),(65,33),(65,65),(40,76)],'L');c.rect(45,50,12,12,'B');c.rect(25,49,10,19,'H')
    poly(c,[(5,33),(30,6),(55,16),(75,33),(40,48)],'R');poly(c,[(30,6),(55,16),(75,33),(40,24)],'r');poly(c,[(5,33),(30,6),(40,24),(40,48)],'R')
    line(c,[(11,28),(40,42),(69,29)],'M',2);line(c,[(20,18),(40,30),(62,23)],'M',2)
    d=round(2*sin(t*2*pi));line(c,[(62,5+d),(54,14+d)],'O',3);poly(c,[(49,18+d),(51,8+d),(60,16+d)],'O');c.outline();return c


def frame_mirror(f,n):
    c=Canvas();t=f/n
    c.rect(22,5,48,68,'H');c.rect(26,9,40,60,'Y');c.rect(29,12,34,54,'C');line(c,[(32,24),(41,15)],'W',3);line(c,[(48,60),(59,49)],'W',3)
    d=round(2*sin(t*2*pi));c.rect(40,25+d,17,18,'S');c.rect(40,25+d,17,5,'H');c.rect(43,34+d,3,3,'K');c.rect(51,34+d,3,3,'K');line(c,[(44,39+d),(49,41+d),(54,39+d)],'K',1);c.rect(37,43+d,23,20-d,'B')
    poly(c,[(5,33+d),(14,27+d),(24,34+d),(24,49+d),(15,54+d),(5,47+d)],'H');c.rect(8,48+d,13,7,'S');poly(c,[(5,55+d),(23,55+d),(29,74),(5,74)],'B');c.outline();return c

THINGS_INTERIOR={
 'door':(frame_door,'A wooden hinged door opens and closes within its frame.'),
 'window':(frame_window,'A four-pane window frames a landscape and drifting cloud.'),
 'curtain':(frame_curtain,'Two fabric curtains draw together and apart over a window.'),
 'wall':(frame_wall,'A vertical brick partition is highlighted as a structural wall.'),
 'floor':(frame_floor,'A downward arrow highlights the tiled horizontal surface at the bottom of a room.'),
 'ceiling':(frame_ceiling,'An upward arrow highlights the overhead interior surface and its light fitting.'),
 'roof':(frame_roof,'A pitched tiled roof covers a small three-dimensional house.'),
 'mirror':(frame_mirror,'A person stands before a framed mirror containing their corresponding reflection.'),
}
