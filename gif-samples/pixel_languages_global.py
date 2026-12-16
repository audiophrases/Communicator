"""Individually authored international and geographical relationship scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def globe(c,cx,cy,r):
    poly(c,[(cx+round(r*cos(a*pi/36)),cy+round(r*sin(a*pi/36))) for a in range(72)],'B')
    def land(pts):poly(c,[(cx+round(x*r/32),cy+round(y*r/32)) for x,y in pts],'G')
    land([(-26,-13),(-17,-25),(-5,-22),(-1,-12),(-11,-5),(-15,2),(-23,-4)])
    land([(-15,4),(-5,8),(-4,16),(-12,28),(-17,15)])
    land([(1,-22),(14,-25),(26,-14),(29,-4),(18,1),(10,-7),(3,-5),(-2,-12)])
    land([(0,-2),(12,0),(15,10),(7,23),(1,15),(-4,6)])
    land([(17,15),(26,13),(29,19),(23,24),(16,22)])


def frame_global(f,n):
    c=Canvas();t=f/n;globe(c,40,40,32)
    # A continuous network links several geographical regions into a global system.
    nodes=[(18,23),(31,51),(48,25),(59,42),(57,59)]
    edges=[(0,1),(0,2),(1,3),(2,3),(3,4),(1,4)]
    k=min(5,int(t*6))
    for i,(a,b) in enumerate(edges):line(c,[nodes[a],nodes[b]],'Y' if i==k else 'W',2)
    for x,y in nodes:c.rect(x-2,y-2,5,5,'O')
    c.outline();return c


def frame_worldwide(f,n):
    c=Canvas();t=f/n
    # Distribution radiates from a central source to destinations around the world.
    globe(c,40,38,25);c.rect(34,32,12,12,'Y');c.rect(39,32,3,12,'O');u=min(1,t*1.35)
    for i,(x,y) in enumerate(((9,11),(70,13),(7,62),(68,64))):
        xx=round(40+(x-40)*u);yy=round(38+(y-38)*u);line(c,[(40,38),(xx,yy)],'W',1);c.rect(xx-3,yy-3,7,7,'T');c.rect(xx-1,yy-3,2,7,'L')
    c.outline();return c


def frame_international(f,n):
    c=Canvas();t=f/n
    # A meeting connects representatives from three different countries.
    for x,col,skin,hair in ((14,'B','E','h'),(40,'P','S','A'),(66,'G','E','H')):
        c.rect(x-6,29,13,14,skin);c.rect(x-6,29,13,4,hair);c.rect(x-9,43,19,17,col)
    c.rect(6,60,68,13,'T');c.rect(7,7,18,12,'W');c.rect(7,7,6,12,'B');c.rect(19,7,6,12,'R');c.rect(31,7,18,12,'K');c.rect(31,11,18,4,'R');c.rect(31,15,18,4,'Y');c.rect(55,7,18,12,'W');c.rect(55,7,6,12,'G');c.rect(67,7,6,12,'R');d=round(3*sin(t*2*pi));line(c,[(23,46),(29,39),(33,33+d)],'E',3);line(c,[(49,46),(55,39),(58,33-d)],'S',3);c.outline();return c


def frame_nation(f,n):
    c=Canvas();t=f/n
    # A shared civic community gathers within a symbolic territorial outline.
    poly(c,[(14,15),(30,8),(48,10),(66,20),(72,39),(65,60),(48,71),(27,66),(9,52),(6,31)],'L');c.rect(37,13,3,24,'N');c.rect(40,13,21,13,'B');c.rect(40,17,21,5,'Y')
    for i,(x,y,col) in enumerate(((19,33,'B'),(40,39,'G'),(61,33,'P'),(29,52,'R'),(52,52,'B'))):
        c.rect(x-5,y,11,11,'E' if i%2 else 'S');c.rect(x-5,y,11,3,'H');c.rect(x-7,y+11,15,12,col)
    d=round(2*sin(t*2*pi));c.rect(40,13+d,21,13,'B');c.rect(40,17+d,21,5,'Y');c.outline();return c


def frame_national(f,n):
    c=Canvas();t=f/n
    # A single country's emblem is shared across multiple public institutions.
    for i,x in enumerate((7,31,55)):
        c.rect(x,38,18,34,'N');poly(c,[(x-1,38),(x+9,29),(x+19,38)],'T');c.rect(x+3,44,4,8,'C');c.rect(x+11,44,4,8,'C');c.rect(x+6,58,6,14,'D');c.rect(x+8,12,2,17,'H');d=round(2*sin(t*2*pi+i));poly(c,[(x+10,12),(x+18,12+d),(x+18,21+d),(x+10,21)],'B');line(c,[(x+10,16),(x+18,16+d)],'Y',2)
    c.outline();return c


def frame_united(f,n):
    c=Canvas();t=f/n
    # Separate groups move together and join hands across a shared space.
    u=min(1,t*1.35);d=round(9*u)
    for x,col,skin,hair in ((14+d,'B','E','h'),(40,'G','S','A'),(66-d,'P','E','H')):
        c.rect(x-6,19,13,14,skin);c.rect(x-6,19,13,4,hair);c.rect(x-8,33,17,23,col);c.rect(x-6,56,6,16,'D');c.rect(x+2,56,6,16,'D');line(c,[(x-8,36),(x-12,44)],skin,4);line(c,[(x+8,36),(x+12,44)],skin,4)
    if u>.6:line(c,[(14+d+12,44),(28,44)],'E',3);line(c,[(52,44),(66-d-12,44)],'S',3)
    c.outline();return c


def frame_foreign(f,n):
    c=Canvas();t=f/n
    # A traveller consults an unfamiliar language sign while visiting another country.
    c.rect(5,6,70,68,'L');c.rect(7,9,66,9,'N');c.rect(42,23,29,18,'B');c.rect(45,28,8,2,'W');c.rect(45,33,19,2,'W');c.rect(54,41,4,22,'N');c.rect(13,20,19,19,'S');c.rect(13,20,19,6,'H');c.rect(10,39,25,25,'P');c.rect(11,64,9,9,'D');c.rect(25,64,9,9,'D');c.rect(35,51,13,20,'T');c.rect(38,45,7,6,'H');d=round(3*sin(t*2*pi));line(c,[(32,42),(38,34),(34,27+d)],'S',4);line(c,[(16,13),(20,9),(24,13),(20,17)],'D',1);c.outline();return c


def frame_immigrant(f,n):
    c=Canvas();t=f/n
    # A person relocates from one home to another across an international boundary.
    for x,col in ((8,'G'),(52,'B')):
        c.rect(x,23,20,22,col);poly(c,[(x-2,23),(x+10,12),(x+22,23)],'R');c.rect(x+7,34,7,11,'H');c.rect(x+3,27,5,5,'W')
    for y in range(8,47,7):c.rect(39,y,2,4,'N')
    u=min(1,t*1.35);x=18+round(37*u);c.rect(x-5,49,11,10,'E');c.rect(x-5,49,11,3,'h');c.rect(x-7,59,15,10,'P');p=round(2*sin(t*6*pi));line(c,[(x-3,69),(x-4+p,74)],'D',3);line(c,[(x+3,69),(x+4-p,74)],'D',3);c.rect(x+8,61,9,11,'T');c.rect(x+10,58,5,4,'H');line(c,[(x+7,60),(x+11,62)],'E',3);c.outline();return c

LANGUAGES_GLOBAL={
 'global':(frame_global,'A network connects several regions into a global system.'),
 'worldwide':(frame_worldwide,'Distribution spreads from one source to destinations around the world.'),
 'international':(frame_international,'Representatives of different countries meet together.'),
 'nation':(frame_nation,'A shared civic community gathers within a symbolic territory.'),
 'national':(frame_national,'A common national emblem appears across several public institutions.'),
 'united':(frame_united,'Previously separated people move together and join hands.'),
 'foreign':(frame_foreign,'A traveller encounters unfamiliar signs while visiting another country.'),
 'immigrant':(frame_immigrant,'A person relocates from one home to another across an international boundary.'),
}
