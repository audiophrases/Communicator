"""Individually drawn tourism, education and visitor experiences. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_attraction(f,n):
    c=Canvas();t=f/n
    # A sightseeing attraction is represented by a large Ferris wheel with arriving visitors.
    c.rect(5,5,70,69,'C');c.rect(5,65,70,9,'G');cx=40;cy=32;r=24;pts=[(cx+round(r*cos(a*pi/32)),cy+round(r*sin(a*pi/32))) for a in range(65)];line(c,pts,'R',3);line(c,[(22,65),(40,32),(58,65)],'N',4)
    for i in range(8):
        a=i*pi/4+t*pi/4;x=cx+round(r*cos(a));y=cy+round(r*sin(a));line(c,[(cx,cy),(x,y)],'N',1);c.rect(x-4,y,8,7,'Y' if i%2 else 'P');c.rect(x-2,y+2,4,3,'W')
    c.rect(10,51,9,10,'E');c.rect(10,51,9,3,'h');c.rect(8,61,13,12,'B');c.rect(63,52,9,9,'S');c.rect(63,52,9,3,'A');c.rect(61,61,13,12,'P');c.outline();return c


def frame_campus(f,n):
    c=Canvas();t=f/n
    # A university campus has several academic buildings arranged around a shared quadrangle.
    c.rect(5,5,70,69,'G');c.rect(32,32,16,42,'T');c.rect(5,43,70,11,'T');
    for x,y,w,h in ((7,9,26,23),(47,9,26,23),(9,56,19,15),(52,56,19,15)):
        c.rect(x,y+5,w,h-5,'L');poly(c,[(x,y+5),(x+w//2,y),(x+w,y+5)],'R');c.rect(x+4,y+11,5,6,'B');c.rect(x+w-9,y+11,5,6,'B');c.rect(x+w//2-2,y+h-7,5,7,'H')
    c.rect(35,12,10,15,'N');c.rect(38,15,4,4,'W');c.rect(38,23,4,4,'B');x=33+round(10*t);c.rect(x,40,4,4,'S');c.rect(x-1,44,6,6,'P');c.rect(57,36,4,4,'E');c.rect(56,40,6,6,'B');c.outline();return c


def frame_statue(f,n):
    c=Canvas();t=f/n
    # A stone figure on a tall pedestal remains motionless while light passes across its surface.
    c.rect(14,65,52,9,'D');c.rect(21,51,38,14,'N');c.rect(25,49,30,4,'W');poly(c,[(30,18),(36,13),(45,13),(51,19),(49,29),(43,34),(35,30)],'N');poly(c,[(32,31),(47,31),(52,41),(46,49),(31,49),(27,40)],'N');line(c,[(31,34),(22,26),(24,16)],'N',7);line(c,[(48,34),(57,41),(52,47)],'N',6);c.rect(21,10,7,9,'N');c.rect(36,20,3,3,'D');c.rect(44,20,3,3,'D');line(c,[(36,27),(44,27)],'n',2);line(c,[(37,34),(34,46)],'W',2);d=round(8*sin(t*pi));c.rect(25+d,56,14,3,'W');c.outline();return c


def frame_yard(f,n):
    c=Canvas();t=f/n
    # A domestic yard is enclosed behind a house, with paving, grass and a moving ball.
    c.rect(5,5,70,69,'G');c.rect(5,5,70,13,'T');c.rect(5,18,70,4,'H');c.rect(5,22,4,52,'T');c.rect(71,22,4,52,'T');c.rect(25,8,30,15,'L');c.rect(35,10,10,13,'H');poly(c,[(9,23),(29,23),(29,74),(9,74)],'N');
    for y in range(27,74,10):c.rect(9,y,20,1,'W')
    c.rect(59,25,5,12,'H');poly(c,[(50,26),(53,18),(62,15),(69,23),(67,33),(54,33)],'g');x=43+round(8*sin(t*2*pi));y=56-round(7*abs(sin(t*4*pi)));poly(c,[(x+round(6*cos(a*pi/12)),y+round(6*sin(a*pi/12))) for a in range(24)],'R');c.rect(x-3,y-3,3,3,'W');c.outline();return c


def frame_guide(f,n):
    c=Canvas();t=f/n
    # A tour guide faces a group, points toward a landmark and holds a small identifying flag.
    c.rect(5,5,70,69,'L');c.rect(46,8,25,26,'N');poly(c,[(43,8),(58,3),(74,8)],'T');c.rect(55,20,7,14,'D');c.rect(16,21,17,18,'S');c.rect(16,21,17,5,'A');c.rect(20,29,3,3,'K');c.rect(27,29,3,3,'K');line(c,[(21,35),(26,36),(29,35)],'H',1);c.rect(13,39,23,29,'B');d=round(3*sin(t*2*pi));line(c,[(34,43),(43,36),(48,24+d)],'S',5);line(c,[(14,44),(8,36)],'S',5);line(c,[(8,37),(8,10)],'H',2);poly(c,[(9,10),(24,12+d),(9,19)],'R');
    for x,y,skin,hair,col in ((45,45,'E','h','G'),(61,48,'S','H','P')):c.rect(x,y,11,11,skin);c.rect(x,y,11,4,hair);c.rect(x-2,y+11,15,16,col)
    c.outline();return c


def frame_tour(f,n):
    c=Canvas();t=f/n
    # A guided sightseeing itinerary visits three distinct landmarks in sequence.
    c.rect(5,5,70,69,'L');c.rect(8,8,19,18,'N');c.rect(8,5,5,5,'N');c.rect(21,5,6,5,'N');c.rect(15,17,5,9,'D');c.rect(52,10,20,17,'T');poly(c,[(49,10),(62,4),(75,10)],'R');
    for x in (55,62,69):c.rect(x,13,3,12,'W')
    c.rect(32,54,18,15,'N');c.rect(37,43,8,11,'D');c.rect(39,37,5,7,'D');line(c,[(17,31),(17,42),(40,42),(62,42),(62,31)],'B',3);line(c,[(40,42),(40,49)],'B',3);pts=[(17,31),(17,42),(40,42),(62,42),(62,31),(62,42),(40,42),(40,49)];u=min(6.99,t*7);i=int(u);v=u-i;x=round(pts[i][0]+v*(pts[i+1][0]-pts[i][0]));y=round(pts[i][1]+v*(pts[i+1][1]-pts[i][1]));c.rect(x-3,y-3,7,7,'O');c.outline();return c


def frame_tourism(f,n):
    c=Canvas();t=f/n
    # Sightseeing travellers photograph a landmark; luggage and a folded visitor map establish the activity.
    c.rect(5,5,70,69,'C');c.rect(5,61,70,13,'T');c.rect(44,29,24,32,'N');c.rect(41,25,30,7,'N');poly(c,[(45,25),(56,9),(67,25)],'R');c.rect(53,42,7,19,'D');c.rect(48,34,4,6,'B');c.rect(61,34,4,6,'B');c.rect(17,19,18,18,'E');c.rect(17,19,18,5,'h');c.rect(30,26,3,3,'K');c.rect(15,37,23,25,'G');c.rect(10,37,7,25,'P');line(c,[(36,41),(43,31),(46,26)],'E',5);c.rect(36,22,13,9,'D');c.rect(45,24,5,5,'N');c.rect(39,20,5,3,'D');c.rect(16,62,8,12,'B');c.rect(28,62,8,12,'B');poly(c,[(42,64),(53,62),(64,65),(61,73),(45,73)],'W');line(c,[(45,68),(52,65),(57,70),(61,67)],'G',1)
    if int(t*5)%5==2:line(c,[(53,21),(59,17)],'Y',2);line(c,[(53,27),(60,27)],'W',2)
    c.outline();return c


def frame_explore(f,n):
    c=Canvas();t=f/n
    # A backpacked explorer advances into an unfamiliar wooded landscape using a map.
    c.rect(5,5,70,69,'C');c.rect(5,36,70,38,'G');poly(c,[(29,74),(42,52),(35,36),(42,36),(52,53),(51,74)],'T');
    for x,y in ((12,13),(29,6),(65,10)):
        c.rect(x-2,y+18,5,23,'H');poly(c,[(x,y),(x-10,y+22),(x+10,y+22)],'g');poly(c,[(x,y+10),(x-12,y+31),(x+12,y+31)],'G')
    x=39+round(4*sin(t*2*pi));c.rect(x-7,30,14,14,'S');c.rect(x-7,30,14,4,'H');c.rect(x-9,44,18,18,'B');c.rect(x-9,43,9,17,'P');d=round(3*sin(t*4*pi));line(c,[(x-4,61),(x-5+d,72)],'D',5);line(c,[(x+4,61),(x+5-d,72)],'D',5);line(c,[(x+8,46),(x+15,43)],'S',4);poly(c,[(x+10,35),(x+19,37),(x+23,45),(x+13,43)],'W');line(c,[(x+13,38),(x+18,40),(x+16,42)],'G',1);c.outline();return c

PLACES_TOURISM={
 'attraction':(frame_attraction,'A Ferris wheel with arriving visitors illustrates a tourist attraction.'),
 'campus':(frame_campus,'Several academic buildings surround a shared university quadrangle.'),
 'statue':(frame_statue,'A stone figure on a pedestal remains motionless as light moves across it.'),
 'yard':(frame_yard,'An enclosed domestic outdoor yard contains paving, grass and a moving ball.'),
 'guide':(frame_guide,'A tour guide with an identifying flag points out a landmark to visitors.'),
 'tour':(frame_tour,'A sightseeing itinerary follows a route between three different landmarks.'),
 'tourism':(frame_tourism,'A sightseeing traveller photographs a landmark while carrying travel equipment and a visitor map.'),
 'explore':(frame_explore,'A backpacked explorer uses a map while moving into a wooded landscape.'),
}
