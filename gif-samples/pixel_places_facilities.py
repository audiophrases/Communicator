"""Individually drawn everyday facilities and public interiors. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_toilet(f,n):
    c=Canvas();t=f/n
    c.rect(12,9,25,36,'W');c.rect(9,8,31,5,'N');c.rect(29,15,5,4,'D');c.rect(16,45,17,14,'N')
    poly(c,[(19,42),(67,42),(65,53),(57,63),(47,67),(24,63)],'W');poly(c,[(19,42),(29,34),(56,34),(67,42),(56,50),(29,50)],'N');poly(c,[(25,42),(33,38),(53,38),(61,42),(53,46),(33,46)],'C')
    poly(c,[(29,61),(47,64),(48,69),(59,72),(59,76),(22,76),(22,71)],'W');c.rect(23,73,34,3,'N')
    a=t*2*pi;line(c,[(43+round(10*cos(a+i*pi/12)),42+round(3*sin(a+i*pi/12))) for i in range(13)],'B',2);c.outline();return c


def frame_room(f,n):
    c=Canvas();t=f/n
    # A cutaway room shows its enclosing walls, floor, doorway and window.
    poly(c,[(6,20),(40,5),(74,20),(74,58),(40,76),(6,58)],'L');poly(c,[(6,20),(40,5),(40,44),(6,58)],'T');poly(c,[(40,5),(74,20),(74,58),(40,44)],'N');poly(c,[(6,58),(40,44),(74,58),(40,76)],'H')
    poly(c,[(13,25),(29,18),(29,36),(13,43)],'B');line(c,[(21,22),(21,39)],'W',2);line(c,[(13,34),(29,27)],'W',2)
    poly(c,[(52,29),(66,35),(66,54),(52,48)],'H');poly(c,[(55,33),(63,37),(63,53),(55,49)],'T');c.rect(60,44,2,3,'Y')
    d=round(2*sin(t*2*pi));line(c,[(13,60),(40,73+d),(67,60)],'O',2);c.outline();return c


def frame_lift(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'N');c.rect(15,18,50,53,'D');c.rect(20,23,40,48,'L');c.rect(22,25,36,46,'W')
    d=round(16*(.5+.5*sin(t*2*pi)));c.rect(20,23,20-d,48,'B');c.rect(40+d,23,20-d,48,'B');c.rect(23,26,3,41,'C');c.rect(54+d//4,26,3,41,'C')
    c.rect(30,8,20,8,'D');poly(c,[(34,13),(38,9),(42,13)],'G');poly(c,[(43,11),(47,15),(49,11)],'W');c.rect(67,36,6,16,'D');c.rect(69,39,2,4,'Y');c.rect(69,46,2,4,'W');c.outline();return c


def frame_stairs(f,n):
    c=Canvas();t=f/n
    # A staircase has successive treads, risers and a continuous handrail.
    for i in range(6):
        x=6+i*11;y=63-i*9;c.rect(x,y,11,74-y,'T');c.rect(x,y,11,3,'L');c.rect(x+8,y+3,3,71-y,'H')
    line(c,[(9,42),(69,5)],'D',4)
    for i in range(6):x=9+i*11;y=42-i*7;line(c,[(x,y),(x,63-i*9)],'D',2)
    i=min(5,int(t*6));x=10+i*11;y=59-i*9;c.rect(x,y,5,3,'O');c.outline();return c


def frame_library(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(8,9,43,60,'H')
    for row in range(3):
        y=12+row*18
        for i in range(6):x=11+i*6;h=9+(i*3+row)%6;c.rect(x,y+15-h,5,h,('R','B','G','Y','P','C')[i]);c.rect(x+1,y+12-h,3,2,'W')
        c.rect(8,y+15,43,4,'T')
    c.rect(47,54,28,5,'T');c.rect(50,59,4,14,'H');c.rect(69,59,4,14,'H')
    c.rect(56,24,14,15,'E');c.rect(56,24,14,4,'h');c.rect(59,32,3,3,'K');c.rect(65,32,3,3,'K');c.rect(54,39,18,15,'G')
    d=round(2*sin(t*2*pi));poly(c,[(49,47),(59,43-d),(63,47),(72,43-d),(74,53),(63,56),(50,53)],'W');line(c,[(63,47),(63,56)],'D',1);c.outline();return c


def frame_school(f,n):
    c=Canvas();t=f/n
    c.rect(5,68,70,7,'G');c.rect(8,26,64,42,'T');poly(c,[(5,26),(40,6),(75,26)],'R');c.rect(32,16,16,12,'L');c.rect(39,18,2,5,'D');c.rect(40,22,4,2,'D')
    for x in (13,24,49,60):c.rect(x,35,8,12,'B');c.rect(x+2,37,4,8,'C')
    c.rect(32,44,16,24,'H');c.rect(35,47,10,19,'C');c.rect(39,47,2,19,'N');c.rect(29,68,22,7,'N')
    d=round(3*sin(t*2*pi));c.rect(66,4,2,23,'D');poly(c,[(68,5),(78,7+d),(78,15+d),(68,13)],'Y');c.outline();return c


def frame_college(f,n):
    c=Canvas();t=f/n
    # A teaching campus with a central academic hall and side classroom buildings.
    c.rect(5,69,70,7,'G');c.rect(5,32,21,35,'T');c.rect(54,32,21,35,'T');c.rect(27,22,26,45,'N');poly(c,[(23,22),(40,9),(57,22)],'H')
    for x in (9,17,58,66):
        for y in (37,49):c.rect(x,y,6,8,'B')
    for x in (31,45):c.rect(x,26,4,31,'W')
    c.rect(36,43,8,24,'D');c.rect(24,67,32,5,'N');poly(c,[(25,8),(40,2),(55,8),(40,14)],'D');c.rect(34,12,12,5,'D');d=round(2*sin(t*2*pi));line(c,[(54,8),(58,12),(58,17+d)],'Y',2);c.outline();return c


def frame_university(f,n):
    c=Canvas();t=f/n
    # An academic institution is represented by a grand hall and a graduation cap.
    c.rect(5,68,70,7,'N');poly(c,[(7,29),(40,11),(73,29)],'T');poly(c,[(16,26),(40,15),(64,26)],'L');c.rect(12,29,56,4,'H')
    for x in (15,28,42,55):c.rect(x,34,8,30,'W');c.rect(x+6,34,2,30,'N');c.rect(x-2,33,12,4,'T');c.rect(x-2,62,12,5,'T')
    c.rect(35,40,10,24,'D');c.rect(10,65,60,4,'T');poly(c,[(19,8),(40,1),(61,8),(40,16)],'D');c.rect(31,11,18,8,'D');d=round(2*sin(t*2*pi));line(c,[(60,8),(65,12),(65,20+d)],'Y',2);c.outline();return c

PLACES_FACILITIES={
 'toilet':(frame_toilet,'A recognizable toilet has a cistern, seat, bowl and flushing water.'),
 'room':(frame_room,'A cutaway interior shows enclosing walls, a floor, window and doorway.'),
 'lift':(frame_lift,'Elevator doors slide open inside a frame with floor indicators.'),
 'stairs':(frame_stairs,'A staircase has successive treads, risers and a continuous handrail.'),
 'library':(frame_library,'A reader sits beside shelves filled with books.'),
 'school':(frame_school,'A school building has classroom windows, entrance and a flag.'),
 'college':(frame_college,'A teaching campus contains a central academic hall and classroom wings.'),
 'university':(frame_university,'A grand academic institution has classical columns and a graduation cap.'),
}
