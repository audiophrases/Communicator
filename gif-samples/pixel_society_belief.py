"""Individually authored belief, religious practice and royal vocabulary scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_religion(f,n):
    c=Canvas();t=f/n
    # Several distinct places of worship represent religious traditions without ranking them.
    c.rect(6,7,68,66,'L');c.rect(9,45,19,24,'T');poly(c,[(7,45),(18,33),(30,45)],'R');c.rect(15,26,6,12,'N');c.rect(17,19,2,9,'D');c.rect(13,22,10,2,'D');c.rect(15,55,7,14,'H')
    c.rect(32,45,20,24,'W');poly(c,[(32,45),(32,38),(37,31),(42,28),(47,31),(52,38),(52,45)],'G');c.rect(53,26,4,43,'N');c.rect(37,54,10,15,'H')
    c.rect(59,42,12,27,'T');poly(c,[(56,42),(65,34),(74,42)],'B');line(c,[(65,17),(58,29),(72,29),(65,17)],'D',1);line(c,[(58,21),(72,21),(65,33),(58,21)],'D',1);c.rect(62,54,6,15,'H')
    d=round(2*sin(t*2*pi));line(c,[(9,12+d),(9,9+d),(71,9+d),(71,12+d)],'Y',2);c.outline();return c


def frame_religious(f,n):
    c=Canvas();t=f/n
    # A person reads a sacred text in a quiet place of worship.
    c.rect(7,7,66,66,'L');poly(c,[(24,8),(56,8),(64,20),(64,66),(16,66),(16,20)],'T');poly(c,[(28,13),(52,13),(58,23),(58,63),(22,63),(22,23)],'N');c.rect(28,19,24,21,'E');c.rect(28,19,24,6,'h');c.rect(33,31,4,2,'D');c.rect(43,31,4,2,'D');c.rect(24,40,32,28,'P');poly(c,[(12,49),(26,45),(40,49),(54,45),(68,49),(68,68),(54,64),(40,68),(26,64),(12,68)],'W');line(c,[(40,49),(40,68)],'H',1)
    for y in (53,57,61):c.rect(17,y,18,1,'N');c.rect(45,y,18,1,'N')
    d=round(3*sin(t*pi));line(c,[(54,48),(60,54),(52+d,60)],'E',4);c.outline();return c


def frame_pray(f,n):
    c=Canvas();t=f/n
    # One example of praying: a person bows their head with hands together.
    d=round(4*sin(t*pi));poly(c,[(22,33),(51,33),(62,62),(15,62)],'B');poly(c,[(15,59),(35,59),(45,69),(21,73),(9,68)],'D');poly(c,[(44,59),(58,59),(67,69),(43,73),(35,69)],'D');c.rect(27,10+d,25,24,'S');c.rect(27,10+d,25,7,'H');c.rect(33,25+d,5,2,'D');c.rect(42,25+d,5,2,'D');line(c,[(24,39),(20,51),(37,44)],'S',5);line(c,[(54,39),(58,51),(43,44)],'S',5);poly(c,[(36,46),(36,37+d),(40,32+d),(44,37+d),(44,46)],'S');line(c,[(40,37+d),(40,44)],'s',1);c.outline();return c


def frame_prayer(f,n):
    c=Canvas();t=f/n
    # A prayer is represented as an utterance in a contemplative setting.
    c.rect(7,7,66,29,'W');c.rect(13,13,54,3,'N');c.rect(13,20,45,3,'N');c.rect(13,27,34,3,'N');poly(c,[(29,36),(43,36),(36,44)],'W');c.rect(25,44,26,19,'E');c.rect(25,44,26,6,'h');c.rect(30,53,5,2,'D');c.rect(41,53,5,2,'D');c.rect(34,58,8,2+round(2*(.5+.5*sin(t*6*pi))),'H');c.rect(21,63,34,10,'P');line(c,[(22,66),(17,60),(21,52)],'E',4);line(c,[(54,66),(60,60),(56,52)],'E',4);c.outline();return c


def frame_god(f,n):
    c=Canvas();t=f/n
    # Symbolic radiant light above a contemplative person, rather than a literal depiction of God.
    for i in range(12):
        a=i*pi/6;d=round(3*sin(t*2*pi));line(c,[(40+round(17*cos(a)),26+round(17*sin(a))),(40+round((23+d)*cos(a)),26+round((23+d)*sin(a)))],'Y',2)
    poly(c,[(40+round(12*cos(a*pi/12)),26+round(12*sin(a*pi/12))) for a in range(24)],'L');c.rect(27,48,25,19,'S');c.rect(27,48,25,6,'H');c.rect(31,57,4,2,'D');c.rect(43,57,4,2,'D');c.rect(23,67,33,6,'B');line(c,[(25,70),(16,61),(19,49)],'S',4);line(c,[(54,70),(63,61),(60,49)],'S',4);c.outline();return c


def frame_priest(f,n):
    c=Canvas();t=f/n
    # A Christian priest in clerical attire conducts a service with an open book.
    c.rect(28,8,24,24,'E');c.rect(28,8,24,6,'h');c.rect(33,19,3,3,'D');c.rect(44,19,3,3,'D');c.rect(36,27,8,2,'H');poly(c,[(28,32),(52,32),(67,72),(13,72)],'W');c.rect(33,32,5,32,'G');c.rect(42,32,5,32,'G');c.rect(36,32,8,5,'K');c.rect(38,33,4,3,'W');d=round(3*sin(t*2*pi));line(c,[(24,43),(16,36),(17,27+d)],'E',4);line(c,[(56,43),(62,49),(56,57)],'E',4);poly(c,[(20,55),(30,52),(40,55),(50,52),(60,55),(60,67),(40,69),(20,67)],'T');line(c,[(40,55),(40,68)],'L',2);c.outline();return c


def frame_royal(f,n):
    c=Canvas();t=f/n
    # A crown resting on a ceremonial cushion represents association with royalty.
    poly(c,[(11,55),(19,46),(61,46),(69,55),(65,70),(15,70)],'P');c.rect(15,65,50,5,'p');c.rect(19,70,4,4,'Y');c.rect(57,70,4,4,'Y');poly(c,[(16,18),(27,31),(40,12),(53,31),(64,18),(58,49),(22,49)],'Y');c.rect(22,42,36,7,'y');c.rect(27,36,7,6,'R');c.rect(37,36,7,6,'B');c.rect(47,36,7,6,'G');d=round(3*sin(t*2*pi));x=40+d;line(c,[(x,5),(x,11)],'W',2);line(c,[(x-3,8),(x+3,8)],'W',2);c.outline();return c

SOCIETY_BELIEF={
 'religion':(frame_religion,'Several different places of worship represent religious traditions.'),
 'religious':(frame_religious,'A person reads a sacred text in a religious setting.'),
 'pray':(frame_pray,'A person bows their head with hands together in one example of praying.'),
 'prayer':(frame_prayer,'A spoken prayer is represented by an utterance during contemplation.'),
 'god':(frame_god,'Radiant light symbolises a divine presence without depicting a deity as a specific person.'),
 'priest':(frame_priest,'A Christian priest conducts a service in clerical attire.'),
 'royal':(frame_royal,'A ceremonial crown represents association with royalty.'),
}
