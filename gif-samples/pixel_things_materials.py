"""Individually drawn materials, containers and construction objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_wood(f,n):
    c=Canvas();t=f/n
    # Cut timber with visible grain and annual growth rings.
    poly(c,[(9,23),(42,8),(70,23),(70,53),(37,70),(9,53)],'T');poly(c,[(9,23),(37,38),(37,70),(9,53)],'H');poly(c,[(37,38),(70,23),(70,53),(37,70)],'T');poly(c,[(9,23),(42,8),(70,23),(37,38)],'L')
    for r in (5,10,15,20):line(c,[(39+round(r*cos(a*pi/24)),23+round(r*.43*sin(a*pi/24))) for a in range(49)],'T',1)
    for i in range(4):line(c,[(40,42+i*6),(55,34+i*6),(68,29+i*6)],'H',1)
    d=round(2*sin(t*2*pi));line(c,[(15+d,32),(25+d,38)],'L',2);c.outline();return c


def frame_metal(f,n):
    c=Canvas();t=f/n
    # A steel bar with sharp edges and a moving reflective highlight.
    poly(c,[(8,22),(49,7),(73,24),(32,41)],'N');poly(c,[(8,22),(32,41),(32,73),(8,54)],'D');poly(c,[(32,41),(73,24),(73,56),(32,73)],'n');poly(c,[(13,22),(49,11),(67,24),(32,37)],'W')
    for i in range(3):line(c,[(37,47+i*8),(68,34+i*8)],'N',2)
    d=round(12*sin(t*pi));poly(c,[(35+d,42-round(d*.4)),(42+d,39-round(d*.4)),(42+d,67-round(d*.4)),(35+d,70-round(d*.4))],'W');c.outline();return c


def frame_plastic(f,n):
    c=Canvas();t=f/n
    # A flexible molded plastic bottle is gently squeezed and returns to shape.
    d=round(4*sin(t*pi));poly(c,[(31,7),(49,7),(49,20),(59,28),(58-d,62),(52,72),(28,72),(22+d,62),(21,28),(31,20)],'C');c.rect(29,6,22,10,'B');c.rect(31,8,18,3,'b')
    poly(c,[(25,30),(30,24),(31+d,60),(28,67),(25+d,58)],'W');poly(c,[(49,26),(55,30),(54-d,60),(51,67),(49-d,57)],'B')
    c.rect(23+d,39,34-2*d,16,'L');line(c,[(35,48),(40,43),(45,48),(40,53),(35,48)],'G',2);c.outline();return c


def frame_material(f,n):
    c=Canvas();t=f/n
    # Three distinct raw-material samples: wood, metal and cloth.
    poly(c,[(6,13),(36,9),(43,31),(13,36)],'T');line(c,[(10,19),(30,15),(36,19)],'H',2);line(c,[(14,28),(38,24)],'H',2)
    poly(c,[(39,17),(68,11),(74,34),(45,40)],'N');line(c,[(46,23),(66,19)],'W',3);line(c,[(49,31),(70,27)],'D',1)
    d=round(2*sin(t*2*pi));poly(c,[(11,48),(49,42),(70,55+d),(33,73),(7,64)],'P')
    for i in range(5):line(c,[(14+i*9,48-i),(9+i*9,64+i)],'M',2)
    for i in range(3):line(c,[(11,52+i*5),(55+i*5,45+i*6+d)],'p',1)
    c.outline();return c


def frame_pipe(f,n):
    c=Canvas();t=f/n
    # A rigid plumbing pipe with a right-angle elbow and a visible open end.
    line(c,[(13,59),(13,25),(20,18),(55,18),(63,26),(63,53)],'D',18);line(c,[(13,59),(13,25),(20,18),(55,18),(63,26),(63,53)],'N',13);line(c,[(10,51),(10,27),(19,15),(54,15)],'W',3)
    c.rect(5,35,16,5,'D');c.rect(45,10,5,16,'D');c.rect(55,43,16,5,'D');poly(c,[(54,53),(58,48),(68,48),(72,53),(68,58),(58,58)],'N');poly(c,[(57,53),(60,50),(66,50),(69,53),(66,56),(60,56)],'D')
    y=59+round(10*t);poly(c,[(63,y),(59,y+5),(60,y+9),(66,y+9),(67,y+5)],'B');c.outline();return c


def frame_tube(f,n):
    c=Canvas();t=f/n
    # An open-ended hollow cylindrical tube lies diagonally across the frame.
    poly(c,[(11,37),(51,9),(68,16),(73,29),(30,65),(14,59)],'N');poly(c,[(20,41),(59,14),(68,16),(73,29),(30,65),(21,57)],'D');line(c,[(16,38),(55,12)],'W',4)
    poly(c,[(7,44),(12,34),(23,33),(34,42),(37,54),(30,65),(19,65),(9,56)],'N');poly(c,[(12,45),(16,39),(23,39),(29,45),(31,53),(26,59),(20,59),(14,54)],'D');poly(c,[(16,46),(20,43),(24,45),(27,52),(24,55),(20,54)],'n')
    d=round(4*sin(t*pi));line(c,[(37+d,34-d),(47+d,27-d)],'W',2);c.outline();return c


def frame_container(f,n):
    c=Canvas();t=f/n
    # A transparent reusable storage container has a fitted lid and visible contents.
    poly(c,[(10,29),(70,29),(65,67),(15,67)],'N');poly(c,[(14,34),(66,34),(61,63),(19,63)],'L')
    for x,y,col in ((24,49,'R'),(39,44,'Y'),(54,50,'G')):c.rect(x-6,y-5,12,11,col)
    c.rect(19,57,42,6,'C');c.rect(17,37,4,19,'W');c.rect(58,37,4,19,'W');d=round(9*sin(t*pi));c.rect(7,22-d,66,8,'B');c.rect(10,22-d,60,3,'C');c.rect(15,30-d,8,5,'b');c.rect(57,30-d,8,5,'b');c.outline();return c


def frame_tin(f,n):
    c=Canvas();t=f/n
    # A cylindrical food tin has a rolled rim, metal base and ring-pull lid.
    poly(c,[(18,15),(28,9),(52,9),(62,15),(62,64),(52,72),(28,72),(18,64)],'N');c.rect(20,25,40,33,'R');c.rect(24,28,32,27,'L');poly(c,[(40,37),(34,33),(28,39),(30,48),(40,52),(50,48),(52,39),(46,33)],'R');c.rect(39,31,3,7,'G');c.rect(20,59,40,5,'D')
    poly(c,[(18,15),(28,9),(52,9),(62,15),(52,22),(28,22)],'W');line(c,[(20,15),(29,11),(51,11),(59,15),(51,19),(29,19),(20,15)],'D',1)
    d=round(2*sin(t*2*pi));line(c,[(33,15),(36,12-d),(44,12-d),(47,15),(44,18),(36,18),(33,15)],'D',2);c.outline();return c

THINGS_MATERIALS={
 'wood':(frame_wood,'A piece of cut timber shows annual growth rings and natural wood grain.'),
 'metal':(frame_metal,'A reflective steel bar shows the characteristic sheen and hard edges of metal.'),
 'plastic':(frame_plastic,'A molded plastic bottle flexes slightly under pressure.'),
 'material':(frame_material,'Three contrasting material samples show wood, metal and woven cloth.'),
 'pipe':(frame_pipe,'A rigid plumbing pipe with an elbow carries water to its open end.'),
 'tube':(frame_tube,'An open-ended cylindrical tube has a clearly visible hollow interior.'),
 'container':(frame_container,'A reusable storage container reveals contents beneath its fitted lid.'),
 'tin':(frame_tin,'A cylindrical metal food tin has a rolled rim and ring-pull lid.'),
}
