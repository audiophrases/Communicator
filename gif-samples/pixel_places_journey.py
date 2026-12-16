"""Individually drawn journey, boarding and timetable concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_entrance(f,n):
    c=Canvas();t=f/n
    c.rect(23,6,50,68,'T');c.rect(36,15,31,59,'H');c.rect(40,19,23,55,'D');poly(c,[(40,19),(53,24),(53,69),(40,74)],'B');c.rect(48,44,3,4,'Y');c.rect(4,70,69,4,'N')
    x=8+round(22*min(1,t*1.6));line(c,[(x,44),(x+18,44)],'G',5);poly(c,[(x+14,35),(x+27,44),(x+14,53)],'G');c.outline();return c


def frame_exit(f,n):
    c=Canvas();t=f/n
    c.rect(5,6,70,68,'N');c.rect(9,10,62,60,'G');c.rect(12,16,24,48,'W');c.rect(16,20,16,44,'g');c.rect(27,39,3,4,'W')
    x=42+round(6*sin(t*pi));c.rect(x-7,20,10,10,'W');line(c,[(x-3,32),(x-7,44),(x+3,48)],'W',6);line(c,[(x-5,34),(x+7,36),(x+11,31)],'W',4);line(c,[(x-7,43),(x-15,54),(x-22,54)],'W',5);line(c,[(x+3,48),(x+10,60)],'W',5)
    line(c,[(43,13),(61,13)],'W',3);poly(c,[(58,8),(67,13),(58,18)],'W');c.outline();return c


def frame_get_on(f,n):
    c=Canvas();t=f/n
    c.rect(29,9,46,54,'Y');c.rect(33,14,16,18,'C');c.rect(53,14,18,18,'B');c.rect(36,36,19,27,'D');c.rect(36,56,19,7,'N');c.rect(59,58,11,12,'D');c.rect(62,61,5,5,'N');c.rect(5,72,70,3,'N')
    p=min(1,t*1.5);x=14+round(30*p);y=29-round(12*p);c.rect(x-6,y,13,13,'S');c.rect(x-6,y,13,4,'H');c.rect(x+2,y+7,3,3,'K');c.rect(x-7,y+13,15,16,'B');d=round(4*sin(t*6*pi)*(1-p));line(c,[(x-3,y+29),(x-3+d,y+40)],'D',4);line(c,[(x+3,y+29),(x+3-d,y+40)],'D',4)
    line(c,[(6,15),(22,15)],'G',3);poly(c,[(19,10),(28,15),(19,20)],'G');c.outline();return c


def frame_get_off(f,n):
    c=Canvas();t=f/n
    c.rect(5,9,46,54,'B');c.rect(9,14,16,18,'C');c.rect(29,14,18,18,'C');c.rect(29,36,19,27,'D');c.rect(29,56,19,7,'N');c.rect(10,58,11,12,'D');c.rect(13,61,5,5,'N');c.rect(5,72,70,3,'N')
    p=min(1,t*1.5);x=39+round(25*p);y=17+round(12*p);c.rect(x-6,y,13,13,'E');c.rect(x-6,y,13,4,'h');c.rect(x+2,y+7,3,3,'K');c.rect(x-7,y+13,15,16,'P');d=round(4*sin(t*6*pi)*(1-p));line(c,[(x-3,y+29),(x-3+d,y+40)],'D',4);line(c,[(x+3,y+29),(x+3-d,y+40)],'D',4)
    line(c,[(51,15),(68,15)],'O',3);poly(c,[(65,10),(74,15),(65,20)],'O');c.outline();return c


def frame_journey(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'G');poly(c,[(5,14),(20,9),(30,16),(24,30),(10,32)],'g');poly(c,[(49,42),(75,33),(75,75),(49,75)],'B')
    pts=[(11,63),(20,53),(28,52),(36,44),(35,33),(45,24),(56,21),(68,9)];line(c,pts,'T',8);line(c,pts,'W',2)
    c.rect(6,58,9,10,'R');c.rect(63,5,10,10,'Y');i=min(6,int(t*7));q=t*7-i;x=round(pts[i][0]+q*(pts[i+1][0]-pts[i][0]));y=round(pts[i][1]+q*(pts[i+1][1]-pts[i][1]));c.rect(x-5,y-4,10,8,'B');c.rect(x-3,y-3,6,3,'C');c.rect(x-5,y+3,3,3,'D');c.rect(x+2,y+3,3,3,'D');c.outline();return c


def frame_delay(f,n):
    c=Canvas();t=f/n
    c.rect(5,9,70,24,'D');c.rect(10,14,17,14,'B');c.rect(13,17,11,7,'C');c.rect(13,25,4,3,'W');c.rect(20,25,4,3,'W');line(c,[(33,20),(46,20)],'W',3);poly(c,[(42,16),(49,20),(42,24)],'W');c.rect(53,15,16,12,'R');c.rect(57,19,8,4,'W')
    x,y=40,54
    for r,col in ((20,'D'),(16,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    line(c,[(40,54),(40,43)],'D',3);a=-pi/2+t*pi*1.5;line(c,[(40,54),(40+round(13*cos(a)),54+round(13*sin(a)))],'R',2);c.rect(38,52,5,5,'D');c.outline();return c


def frame_timetable(f,n):
    c=Canvas();t=f/n
    c.rect(6,5,68,70,'D');c.rect(10,9,60,62,'W');c.rect(10,9,60,12,'B');c.rect(15,13,13,5,'C');c.rect(36,13,10,5,'W');c.rect(53,13,12,5,'W')
    for i in range(5):
        y=25+i*9;c.rect(12,y,56,7,'N' if i%2==0 else 'L');c.rect(16,y+1,8,5,'B');c.rect(32,y+1,5,5,'D');c.rect(40,y+1,6,5,'D');c.rect(54,y+1,10,5,'G')
    y=24+min(4,int(t*5))*9;line(c,[(11,y),(69,y),(69,y+8),(11,y+8),(11,y)],'O',2);c.outline();return c


def frame_lost(f,n):
    c=Canvas();t=f/n
    # An uncertain traveller faces branching paths while examining a map.
    c.rect(5,50,70,24,'G');poly(c,[(32,74),(48,74),(44,51),(72,32),(66,23),(40,42),(13,23),(7,32),(36,51)],'T')
    c.rect(30,18,20,20,'S');c.rect(30,18,20,5,'A');d=round(2*sin(t*2*pi));c.rect(34+d,27,3,3,'K');c.rect(43+d,27,3,3,'K');line(c,[(36,35),(40,32),(44,35)],'K',1);c.rect(29,38,22,18,'P');c.rect(32,56,6,13,'D');c.rect(43,56,6,13,'D')
    poly(c,[(18,41),(30,37),(40,42),(50,37),(62,41),(62,55),(50,51),(40,56),(30,51),(18,55)],'L');line(c,[(30,37),(30,51)],'N',1);line(c,[(50,37),(50,51)],'N',1);line(c,[(22,48),(35,45),(48,48),(57,43)],'B',2)
    line(c,[(35,7),(38,4),(43,4),(46,7),(46,10),(40,13),(40,15)],'O',3);c.rect(39,18,3,3,'O');c.outline();return c

PLACES_JOURNEY={
 'entrance':(frame_entrance,'An inward arrow points into an open doorway.'),
 'exit':(frame_exit,'A person and outward arrow form a recognizable exit sign.'),
 'get on':(frame_get_on,'A passenger approaches and boards a bus through its open door.'),
 'get off':(frame_get_off,'A passenger steps down from an open bus door onto the pavement.'),
 'journey':(frame_journey,'A vehicle follows a winding route between two marked locations.'),
 'delay':(frame_delay,'A departure indicator remains blocked while the clock advances.'),
 'timetable':(frame_timetable,'A structured departure board displays successive transport entries.'),
 'lost':(frame_lost,'A confused traveller consults a map at branching paths.'),
}
