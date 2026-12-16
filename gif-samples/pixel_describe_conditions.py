"""Individually drawn everyday conditions and availability. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_available(f,n):
    c=Canvas();t=f/n
    # An unoccupied restaurant table is ready for a customer.
    c.rect(5,66,70,8,'N');c.rect(9,24,16,23,'B');c.rect(9,24,4,36,'b');c.rect(13,45,16,6,'B');c.rect(24,51,4,15,'D');c.rect(55,24,16,23,'B');c.rect(67,24,4,36,'b');c.rect(51,45,16,6,'B');c.rect(52,51,4,15,'D')
    poly(c,[(23,38),(33,29),(47,29),(57,38),(47,47),(33,47)],'L');c.rect(37,47,6,19,'H');c.rect(28,66,24,4,'H');c.rect(35,32,10,6,'W')
    d=round(2*sin(t*2*pi));line(c,[(30,13+d),(38,21+d),(52,6+d)],'G',4);c.outline();return c


def frame_closed(f,n):
    c=Canvas();t=f/n
    # A shop has its roller shutter fully lowered, with a closed padlock.
    c.rect(6,7,68,66,'T');c.rect(10,9,60,13,'R')
    for x in range(10,70,12):c.rect(x,9,6,13,'W')
    c.rect(14,25,52,48,'D');c.rect(17,27,46,43,'N')
    for y in range(28,70,6):c.rect(17,y,46,2,'D')
    line(c,[(35,51),(35,45),(38,42),(43,42),(46,45),(46,51)],'D',4);c.rect(31,50,19,15,'Y');c.rect(39,54,4,6,'H')
    d=round(2*sin(t*2*pi));c.rect(34+d,52,3,9,'L');c.outline();return c


def frame_busy(f,n):
    c=Canvas();t=f/n
    # A person handles a phone, paperwork and a computer at the same time.
    c.rect(5,53,70,8,'T');c.rect(10,61,5,13,'H');c.rect(65,61,5,13,'H');c.rect(29,9,23,23,'E');c.rect(29,9,23,6,'h');line(c,[(33,20),(38,22)],'K',2);line(c,[(43,22),(48,20)],'K',2);c.rect(36,28,10,2,'K');c.rect(26,32,29,21,'B')
    c.rect(8,32,19,17,'D');c.rect(10,34,15,12,'C');c.rect(15,49,6,4,'N');c.rect(8,52,19,3,'N');line(c,[(53,36),(60,26),(53,18)],'E',6);c.rect(50,12,6,14,'D')
    d=round(3*sin(t*4*pi));line(c,[(27,38),(22,49),(39+d,53)],'E',5);c.rect(32,54,24,5,'W');c.rect(59,42,12,10,'W');c.rect(62,38,12,10,'L');line(c,[(65,12),(65,23)],'R',3);c.rect(64,27,3,3,'R');c.outline();return c


def frame_crowded(f,n):
    c=Canvas();t=f/n
    # A confined public space is packed with overlapping people.
    c.rect(5,6,70,69,'N');c.rect(8,9,64,61,'L')
    for row in range(3):
        for col in range(4):
            x=15+col*16+(row%2)*2;y=11+row*19;d=round(sin(t*2*pi+col+row));skin=('S','E')[(col+row)%2]
            c.rect(x-6,y+d,12,12,skin);c.rect(x-6,y+d,12,3,('H','h','A')[(row+col)%3]);c.rect(x-3,y+5+d,2,2,'K');c.rect(x+2,y+5+d,2,2,'K');c.rect(x-8,y+12+d,16,13,('B','G','P','R')[(row+col)%4])
    c.outline();return c


def frame_quiet(f,n):
    c=Canvas();t=f/n
    # A person reads in a hushed room, with a small low-amplitude sound trace.
    c.rect(5,5,70,69,'L');c.rect(9,9,25,29,'B');c.rect(12,12,19,23,'C');c.rect(20,12,3,23,'W');c.rect(5,65,70,9,'T')
    c.rect(30,18,24,24,'S');c.rect(30,18,24,6,'H');line(c,[(34,31),(39,33)],'K',2);line(c,[(45,33),(50,31)],'K',2);c.rect(28,42,28,23,'G')
    poly(c,[(19,48),(36,44),(42,49),(54,44),(66,48),(63,62),(42,59),(21,62)],'W');line(c,[(42,49),(42,59)],'N',1)
    d=round(sin(t*2*pi));line(c,[(45,10),(50,10),(53,10+d),(56,10-d),(60,10),(69,10)],'B',2);c.outline();return c


def frame_noisy(f,n):
    c=Canvas();t=f/n
    # A person covers their ears beside a large loudspeaker emitting strong waves.
    c.rect(6,18,28,53,'D');c.rect(10,22,20,45,'N');c.rect(15,27,10,10,'D');poly(c,[(12,49),(17,42),(24,42),(29,49),(29,57),(24,63),(17,63),(12,57)],'D');c.rect(17,49,7,7,'B')
    c.rect(48,26,23,24,'E');c.rect(48,26,23,6,'h');line(c,[(52,38),(57,36)],'K',2);line(c,[(62,36),(67,38)],'K',2);line(c,[(55,46),(60,43),(65,46)],'K',2);c.rect(46,50,27,23,'P');line(c,[(48,56),(41,43),(48,37)],'E',6);line(c,[(71,56),(76,43),(71,37)],'E',6)
    d=round(3*sin(t*4*pi));line(c,[(35,17),(39+d,23),(35,29),(39+d,35)],'R',3);line(c,[(36,50),(40+d,56),(36,62)],'O',3);c.outline();return c


def frame_free(f,n):
    c=Canvas();t=f/n
    # Free as liberty: a bird flies out of an open cage.
    c.rect(7,22,30,44,'N');c.rect(9,25,26,38,'L');poly(c,[(7,22),(11,12),(22,7),(33,12),(37,22)],'N');c.rect(14,25,2,38,'D');c.rect(21,14,2,49,'D');c.rect(28,25,2,13,'D');c.rect(5,65,34,5,'D');poly(c,[(35,39),(45,33),(45,56),(35,63)],'N');line(c,[(40,36),(40,59)],'D',2)
    x=40+round(22*t);y=33-round(15*t);d=round(6*sin(t*4*pi));poly(c,[(x-9,y),(x,y-6),(x+8,y-5),(x+11,y),(x+5,y+5),(x-4,y+6)],'B');poly(c,[(x-3,y),(x-10,y-9-d),(x+3,y-4),(x+6,y)],'C');poly(c,[(x+10,y-2),(x+15,y),(x+10,y+2)],'Y');c.rect(x+6,y-3,2,2,'K');c.outline();return c


def frame_private(f,n):
    c=Canvas();t=f/n
    # A personal diary remains protected by a small lock.
    c.rect(14,7,50,66,'D');c.rect(18,10,44,59,'P');c.rect(18,10,7,59,'p');c.rect(25,65,37,4,'W');c.rect(29,20,22,12,'L');c.rect(32,23,16,2,'T');c.rect(32,27,11,2,'T');c.rect(53,37,15,13,'H')
    line(c,[(54,43),(54,36),(57,33),(63,33),(66,36),(66,43)],'N',4);c.rect(51,42,18,16,'Y');c.rect(58,46,4,7,'H');d=round(2*sin(t*2*pi));c.rect(54+d,44,3,10,'L');c.outline();return c

CONDITIONS={
 'available':(frame_available,'An unoccupied restaurant table is prepared and available for a customer.'),
 'closed':(frame_closed,'A shop has its roller shutter fully lowered and a closed padlock.'),
 'busy':(frame_busy,'A person handles a phone, paperwork and a computer simultaneously.'),
 'crowded':(frame_crowded,'Many people occupy a confined space with little room between them.'),
 'quiet':(frame_quiet,'A person reads in a hushed room with a low-amplitude sound trace.'),
 'noisy':(frame_noisy,'A person covers their ears beside a loudspeaker emitting strong sound waves.'),
 'free':(frame_free,'A bird flies out of an open cage, representing freedom in the sense of lliure.'),
 'private':(frame_private,'A personal diary is protected from others by a lock.'),
}
