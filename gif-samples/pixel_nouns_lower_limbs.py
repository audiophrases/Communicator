"""Lower-limb anatomy: leg, knee and foot."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_leg(f,n):
    t=f/n;c=Canvas()
    d=round(4*sin(t*2*pi))
    c.rect(23,5,30,17,'B');c.rect(23,18,30,4,'b')
    poly(c,[(26,22),(49,22),(45,39),(42,45),(44+d,56),(40+d,67),(28+d,67),(26+d,56),(30,44),(25,34)],'S')
    poly(c,[(39,25),(47,25),(42,41),(39,45),(41+d,55),(36+d,64),(32+d,64),(35+d,54),(34,44)],'s')
    poly(c,[(28+d,65),(40+d,65),(43+d,70),(55+d,70),(59+d,74),(57+d,77),(27+d,77),(24+d,73)],'S')
    line(c,[(7,23),(7,75)],'O',3)
    c.rect(7,23,9,3,'O');c.rect(7,73,9,3,'O')
    c.outline();return c


def frame_knee(f,n):
    t=f/n;c=Canvas()
    # A seated leg includes shorts, horizontal thigh, bent knee, calf and foot.
    c.rect(7,38,21,6,'T');c.rect(9,44,5,29,'t')
    poly(c,[(10,15),(29,15),(35,25),(35,39),(10,39)],'B')
    c.rect(28,24,7,15,'b')
    poly(c,[(35,24),(49,24),(57,29),(59,38),(55,44),(40,43),(35,38)],'S')
    poly(c,[(45,39),(57,38),(57,53),(53,65),(55,68),(66,68),(71,72),(68,76),(42,76),(40,72),(44,64),(43,52)],'S')
    line(c,[(39,38),(48,39),(48,52),(46,63)],'s',3)
    poly(c,[(49,26),(55,27),(59,33),(58,39),(53,44),(47,40),(46,33)],'Y')
    c.rect(50,29,5,5,'L')
    d=round(3*sin(t*2*pi))
    poly(c,[(65,5+d),(71,9+d),(62,22+d),(67,25+d),(53,27+d),(53,13+d),(57,17+d)],'O')
    c.outline();return c


def frame_foot(f,n):
    t=f/n;c=Canvas()
    d=round(2*sin(t*2*pi))
    # Side view, bare ankle, heel, arch and toes.
    poly(c,[(17,8),(37,8),(37,29),(41,38),(51,45),(63,46),(72,50+d),(75,56+d),(72,63+d),(58,67),(34,65),(22,70),(12,65),(9,53),(14,37)],'S')
    poly(c,[(18,14),(25,14),(23,37),(18,49),(19,58),(27,61),(36,57),(51,60),(66,57),(70,60+d),(58,65),(35,63),(22,68),(12,63),(11,53)],'s')
    c.rect(28,32,7,5,'E')
    line(c,[(56,49),(64,51),(67,56+d)],'e',2)
    c.rect(65,49+d,5,4,'L')
    c.outline();return c


NOUNS_LOWER_LIMBS={
 'leg':(frame_leg,'A full bare leg extending from shorts to the foot, with a bracket identifying the entire limb.'),
 'knee':(frame_knee,'A seated bent leg with shorts and a visible foot, with the knee joint highlighted in gold.'),
 'foot':(frame_foot,'An enlarged bare foot in side profile, showing ankle, heel, arch and toes.'),
}
