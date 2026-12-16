"""Individually drawn household appliances and fixtures. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_fridge(f,n):
    c=Canvas();t=f/n
    c.rect(16,5,49,70,'D');c.rect(19,8,43,64,'N');c.rect(22,11,37,18,'W');c.rect(22,32,37,37,'C');c.rect(24,16,5,9,'D');c.rect(24,36,5,13,'D');c.rect(22,29,37,3,'D')
    d=round(14*sin(t*pi));c.rect(30,35,27,30,'L');c.rect(30,48,27,3,'N');c.rect(34,40,7,8,'G');c.rect(44,37,9,11,'W');c.rect(34,54,9,8,'R');c.rect(46,54,8,8,'Y')
    poly(c,[(22,32),(59-d,32),(59-d,69),(22,69)],'W');c.rect(25,36,4,13,'D');c.rect(19,72,8,4,'D');c.rect(54,72,8,4,'D');c.outline();return c


def frame_oven(f,n):
    c=Canvas();t=f/n
    c.rect(8,10,64,63,'D');c.rect(11,13,58,14,'N')
    for x in (20,40,60):c.rect(x-4,17,8,7,'D');c.rect(x-1,17,2,4,'W')
    c.rect(12,30,56,39,'N');c.rect(16,34,48,30,'D');c.rect(19,37,42,24,'T');c.rect(19,37,42,3,'O');c.rect(19,58,42,3,'O');c.rect(23,51,34,3,'N');poly(c,[(26,50),(31,44),(49,44),(54,50)],'Y');c.rect(29,46,22,3,'L')
    d=round(2*sin(t*2*pi));line(c,[(25,39+d),(22,43+d)],'W',1);line(c,[(53,39-d),(57,43-d)],'W',1);c.rect(18,30,44,4,'H');c.outline();return c


def frame_cooker(f,n):
    c=Canvas();t=f/n
    # Gas hob with four burners, one visibly lit beneath a pan.
    poly(c,[(7,23),(59,12),(74,49),(22,64)],'N');poly(c,[(22,64),(74,49),(74,58),(22,73)],'D');poly(c,[(7,23),(22,64),(22,73),(7,32)],'D')
    for x,y in ((23,29),(49,23),(34,48),(60,42)):
        poly(c,[(x-9,y),(x-5,y-6),(x+5,y-6),(x+9,y),(x+5,y+6),(x-5,y+6)],'D');c.rect(x-3,y-3,6,6,'N');line(c,[(x-11,y),(x+11,y)],'D',2);line(c,[(x,y-8),(x,y+8)],'D',2)
    d=round(2*sin(t*4*pi));poly(c,[(23,34),(17,26),(21,20+d),(25,26),(29,19-d),(32,28)],'B');poly(c,[(14,15),(35,15),(35,23),(31,27),(18,27),(14,23)],'H');line(c,[(34,18),(48,15)],'H',4)
    for x,y in ((31,65),(44,61),(57,57),(68,53)):c.rect(x,y,5,4,'W')
    # Steam above the heated saucepan remains visible beyond the cookware silhouette.
    for i,x in enumerate((19,28)):
        rise=round((t*8+i*4)%8);line(c,[(x,13-rise),(x-2,10-rise),(x+1,7-rise)],'N',1)
    c.outline();return c


def frame_lamp(f,n):
    c=Canvas();t=f/n
    # A table lamp casts an expanding pool of warm light.
    d=round(3*sin(t*pi));poly(c,[(25,36),(55,36),(68+d,71),(12-d,71)],'L');c.rect(37,34,6,34,'H');poly(c,[(24,68),(56,68),(64,74),(16,74)],'T');poly(c,[(24,8),(56,8),(66,38),(14,38)],'Y');poly(c,[(24,8),(34,8),(28,38),(14,38)],'y');c.rect(15,35,50,4,'H');c.rect(37,39,6,4,'W');c.outline();return c


def frame_heating(f,n):
    c=Canvas();t=f/n
    # Warm air rises from a radiator installed against a wall.
    c.rect(5,5,70,69,'L');c.rect(5,68,70,6,'T');c.rect(13,28,54,34,'N')
    for x in range(16,65,8):c.rect(x,25,6,39,'W');c.rect(x+4,28,2,33,'N')
    c.rect(8,33,6,10,'D');c.rect(9,25,4,8,'N');c.rect(20,64,4,5,'D');c.rect(57,64,4,5,'D')
    for i,x in enumerate((24,40,56)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,24),(x-3,18),(x+2,12+d),(x,6+d)],'O',2)
    c.outline();return c


def frame_iron(f,n):
    c=Canvas();t=f/n
    # A steam iron travels across a piece of fabric, flattening creases.
    c.rect(5,56,70,17,'B');c.rect(5,56,70,3,'C');d=round(15*sin(t*pi));x=10+d
    for xx in range(x+47,72,7):line(c,[(xx,59),(xx-2,64),(xx+2,70)],'b',2)
    poly(c,[(x,52),(x+10,34),(x+31,28),(x+43,36),(x+47,52)],'N');poly(c,[(x,52),(x+47,52),(x+47,56),(x,56)],'D');poly(c,[(x+14,34),(x+15,19),(x+22,15),(x+36,15),(x+42,21),(x+39,34),(x+32,31),(x+33,23),(x+23,23),(x+21,32)],'B');c.rect(x+18,41,20,7,'C');line(c,[(x+42,27),(x+49,18),(70,18)],'D',2)
    for i in range(3):c.rect(x+8+i*12,56+round(3*sin(t*pi+i)),3,2,'W')
    c.outline();return c


def frame_clock(f,n):
    c=Canvas();t=f/n
    x=y=40
    for r,col in ((34,'H'),(30,'T'),(27,'W')):poly(c,[(x+round(r*cos(i*pi/32)),y+round(r*sin(i*pi/32))) for i in range(64)],col)
    for i in range(12):a=i*pi/6;line(c,[(40+round(22*cos(a)),40+round(22*sin(a))),(40+round(25*cos(a)),40+round(25*sin(a)))],'D',2)
    line(c,[(40,40),(29,28)],'D',4);line(c,[(40,40),(55,21)],'D',3);a=t*2*pi;line(c,[(40,40),(40+round(24*cos(a)),40+round(24*sin(a)))],'R',1);c.rect(38,38,5,5,'H');c.outline();return c


def frame_alarm(f,n):
    c=Canvas();t=f/n
    d=round(2*sin(t*8*pi));x=40+d;y=42
    for r,col in ((26,'R'),(22,'W')):poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    poly(c,[(x-29,20),(x-22,9),(x-13,9),(x-7,17),(x-22,26)],'Y');poly(c,[(x+29,20),(x+22,9),(x+13,9),(x+7,17),(x+22,26)],'Y');c.rect(x-19,64,6,10,'D');c.rect(x+13,64,6,10,'D');line(c,[(x,42),(x-10,32)],'D',3);line(c,[(x,42),(x+13,27)],'D',2);c.rect(x-2,40,5,5,'R')
    line(c,[(6,8),(11,4)],'O',2);line(c,[(5,19),(10,22)],'O',2);line(c,[(69,4),(74,8)],'O',2);line(c,[(70,22),(75,19)],'O',2);c.outline();return c

THINGS_APPLIANCES={
 'fridge':(frame_fridge,'A refrigerator door opens to reveal chilled food stored on shelves.'),
 'oven':(frame_oven,'A kitchen oven has controls, a glass door and food baking inside.'),
 'cooker':(frame_cooker,'A four-burner kitchen gas hob heats a saucepan over a visible flame.'),
 'lamp':(frame_lamp,'A table lamp with a lampshade casts warm light.'),
 'heating':(frame_heating,'Warm air rises from a domestic radiator.'),
 'iron':(frame_iron,'A steam iron flattens creases in fabric, using the planxa sense.'),
 'clock':(frame_clock,'A round analog clock shows rotating hands and hour markings.'),
 'alarm':(frame_alarm,'An alarm clock rings and shakes beneath its two bells.'),
}
