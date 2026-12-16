"""Individually drawn settlements and geographical concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_city(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(5,59,70,15,'N')
    for i,(x,y,w,col) in enumerate(((6,26,13,'T'),(20,12,16,'B'),(37,23,11,'D'),(49,6,16,'N'),(66,32,8,'P'))):
        c.rect(x,y,w,59-y,col)
        for yy in range(y+5,55,9):
            for xx in range(x+3,x+w-2,6):c.rect(xx,yy,3,5,'Y' if (xx+yy)%3==0 else 'W')
    c.rect(5,65,70,2,'W');x=7+round(48*t);c.rect(x,60,17,8,'R');c.rect(x+4,56,9,5,'B');c.rect(x+2,67,4,4,'D');c.rect(x+12,67,4,4,'D');c.outline();return c


def frame_town(f,n):
    c=Canvas();t=f/n
    # A medium-sized settlement surrounds a civic square, with low-rise buildings and streets.
    c.rect(5,5,70,69,'C');c.rect(5,27,70,47,'L');c.rect(31,35,18,39,'N');c.rect(5,52,70,12,'N')
    for x,y,col in ((8,20,'R'),(52,19,'B'),(9,65,'O'),(54,65,'P')):
        h=28 if y<40 else 9;c.rect(x,y,18,h,'T');poly(c,[(x-2,y),(x+9,y-9),(x+20,y)],col);c.rect(x+3,y+4,5,5,'C');c.rect(x+11,y+4,4,5,'C')
    c.rect(32,12,16,24,'T');poly(c,[(29,12),(40,3),(51,12)],'H');c.rect(37,16,6,6,'W');c.rect(39,17,2,4,'D');c.rect(36,27,8,9,'H')
    x=8+round(54*t);c.rect(x,55,11,6,'B');c.rect(x+2,54,6,3,'C');c.outline();return c


def frame_country(f,n):
    c=Canvas();t=f/n
    # A defined national territory is highlighted within a larger geographical map.
    c.rect(5,5,70,70,'B');poly(c,[(7,12),(24,7),(39,10),(47,5),(65,11),(75,23),(66,41),(70,55),(55,68),(35,73),(22,61),(7,55)],'G')
    pts=[(27,20),(43,16),(52,26),(47,38),(53,49),(39,57),(24,50),(20,35)]
    poly(c,pts,'Y');line(c,pts+[pts[0]],'D',2)
    line(c,[(7,30),(20,35)],'g',2);line(c,[(43,16),(47,5)],'g',2);line(c,[(53,49),(70,55)],'g',2);line(c,[(24,50),(22,61)],'g',2)
    d=round(2*sin(t*2*pi));c.rect(34,28-d,3,17,'H');poly(c,[(37,28-d),(47,28-d),(47,36-d),(37,36-d)],'R');c.outline();return c


def frame_world(f,n):
    c=Canvas();t=f/n;x,y=40,40
    for r,col in ((35,'b'),(32,'B')):poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    # Recognizable simplified landmasses on a spherical Earth.
    poly(c,[(18,13),(27,9),(38,15),(35,22),(28,26),(25,35),(18,31),(12,23)],'G');poly(c,[(27,36),(38,39),(42,48),(36,62),(29,69),(25,56),(28,48),(22,41)],'G')
    poly(c,[(42,15),(52,10),(62,16),(69,26),(64,33),(55,29),(52,37),(43,34),(39,26)],'G');poly(c,[(46,36),(57,37),(60,46),(54,57),(48,62),(42,49),(40,40)],'G');poly(c,[(60,54),(68,53),(71,61),(63,66),(57,62)],'G')
    d=round(2*sin(t*2*pi));line(c,[(10,36+d),(25,40+d),(55,40+d),(70,36+d)],'C',1);line(c,[(40,9),(34+d,23),(33+d,40),(35+d,57),(40,71)],'C',1);c.outline();return c


def frame_area(f,n):
    c=Canvas();t=f/n
    # One bounded region is selected within a larger map.
    c.rect(5,5,70,70,'L');line(c,[(5,24),(75,48)],'N',6);line(c,[(29,5),(48,75)],'C',7);line(c,[(5,62),(75,14)],'T',4)
    pts=[(12,11),(25,8),(33,29),(25,43),(10,36)]
    poly(c,pts,'Y');d=round(2*sin(t*2*pi));line(c,[(x+d,y) for x,y in pts+[pts[0]]],'O',3)
    for x,y in ((51,13),(57,56),(14,56),(65,30)):c.rect(x,y,7,9,'G')
    c.outline();return c


def frame_place(f,n):
    c=Canvas();t=f/n
    # A map pin identifies one particular physical location.
    c.rect(5,7,70,66,'L');line(c,[(5,24),(75,53)],'T',5);line(c,[(19,7),(27,73)],'C',7);line(c,[(5,58),(75,15)],'N',4)
    for x,y in ((12,13),(52,13),(13,56),(57,58)):c.rect(x,y,10,9,'G')
    d=round(3*sin(t*2*pi));poly(c,[(29,18+d),(40,12+d),(51,18+d),(56,29+d),(52,41+d),(40,58+d),(28,41+d),(24,29+d)],'R')
    poly(c,[(34,25+d),(46,25+d),(48,30+d),(44,36+d),(36,36+d),(32,30+d)],'W');c.outline();return c


def frame_centre(f,n):
    c=Canvas();t=f/n
    # A town square at the intersection of several streets represents the central area.
    c.rect(5,5,70,70,'T');c.rect(31,5,18,70,'N');c.rect(5,31,70,18,'N');c.rect(23,23,34,34,'L')
    for x,y in ((8,8),(54,8),(8,54),(54,54)):c.rect(x,y,17,17,'H');c.rect(x+3,y+3,11,11,'R')
    x,y=40,40
    for r,col in ((12,'N'),(9,'C')):poly(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(24)],col)
    d=round(3*sin(t*2*pi));line(c,[(40,40),(40,30-d)],'B',3);c.rect(38,28-d,4,4,'W');c.outline();return c


def frame_outside(f,n):
    c=Canvas();t=f/n
    # A person leaves the enclosed interior of a house and stands in open air.
    c.rect(5,5,70,69,'C');c.rect(5,61,70,13,'G');c.rect(7,22,32,39,'T');poly(c,[(4,22),(23,8),(42,22)],'R');c.rect(19,34,14,27,'D');c.rect(9,30,7,10,'B');c.rect(60,8,10,10,'Y')
    x=29+round(28*min(1,t*1.6));c.rect(x-6,32,13,13,'E');c.rect(x-6,32,13,4,'h');c.rect(x+2,39,3,3,'K');c.rect(x-7,45,15,14,'G');d=round(4*sin(t*8*pi));line(c,[(x-3,59),(x-3+d,69)],'D',4);line(c,[(x+3,59),(x+3-d,69)],'D',4);c.outline();return c

PLACES_GEOGRAPHY={
 'city':(frame_city,'A dense skyline of tall buildings stands above a busy urban street.'),
 'town':(frame_town,'A medium-sized settlement of low-rise buildings surrounds a civic square.'),
 'country':(frame_country,'A national territory with a defined border is highlighted on a larger map.'),
 'world':(frame_world,'A spherical Earth displays simplified continental landmasses.'),
 'area':(frame_area,'A particular bounded region is highlighted within a larger geographical map.'),
 'place':(frame_place,'A map pin identifies one specific physical location.'),
 'centre':(frame_centre,'A town square with a fountain occupies the central intersection of streets.'),
 'outside':(frame_outside,'A person leaves a house and stands in the open air.'),
}
