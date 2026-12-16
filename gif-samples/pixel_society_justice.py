"""Individually authored justice and public-safety illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_crime(f,n):
    c=Canvas();t=f/n
    # An investigator documents a damaged shop window as an example of a crime.
    c.rect(6,7,68,66,'L');c.rect(9,10,62,7,'B');c.rect(12,21,35,34,'C');c.rect(12,21,35,4,'T');c.rect(12,51,35,4,'T');c.rect(12,21,4,34,'T');c.rect(43,21,4,34,'T');poly(c,[(23,30),(29,26),(35,33),(31,39),(36,49),(25,44),(20,38)],'D');line(c,[(23,30),(17,26)],'W',1);line(c,[(35,33),(42,28)],'W',1);line(c,[(31,39),(42,44)],'W',1);c.rect(53,34,14,15,'E');c.rect(53,34,14,5,'h');c.rect(50,49,20,24,'B');c.rect(37,54,17,14,'W');c.rect(39,57,12,2,'N');d=round(4*sin(t*2*pi));line(c,[(54,51),(49,53),(44+d,61)],'E',3);c.outline();return c


def frame_criminal(f,n):
    c=Canvas();t=f/n
    # A fictional convicted offender is identified by the outcome of a court proceeding, not appearance.
    c.rect(5,6,70,68,'L');c.rect(9,9,29,25,'W');c.rect(13,13,21,3,'N');c.rect(13,20,18,2,'N');line(c,[(15,27),(19,30),(27,23)],'G',2);c.rect(44,11,26,22,'T');c.rect(49,16,16,12,'W');c.rect(51,19,12,2,'N');c.rect(27,39,23,20,'S');c.rect(27,39,23,6,'H');c.rect(23,59,31,14,'P');c.rect(32,48,3,3,'D');c.rect(42,48,3,3,'D');c.rect(34,54,10,2,'H');d=round(2*sin(t*2*pi));line(c,[(20,36+d),(28,36+d),(28,40+d)],'O',2);line(c,[(60,36+d),(51,36+d),(51,40+d)],'O',2);c.outline();return c


def frame_arrest(f,n):
    c=Canvas();t=f/n
    # An officer approaches a person and indicates custody, without depicting force.
    x=12+round(12*min(1,t*1.35));c.rect(x,10,18,19,'E');c.rect(x-2,10,22,6,'B');c.rect(x-3,29,24,28,'B');c.rect(x+1,57,8,16,'D');c.rect(x+12,57,8,16,'D');c.rect(x+13,34,5,6,'Y');c.rect(49,12,19,19,'S');c.rect(49,12,19,6,'H');c.rect(46,31,25,26,'G');c.rect(49,57,8,16,'D');c.rect(61,57,8,16,'D');line(c,[(x+20,34),(x+25,40),(45,42)],'E',4);line(c,[(48,37),(43,45),(45,52)],'S',4);c.rect(42,49,8,5,'N');c.outline();return c


def frame_prison(f,n):
    c=Canvas();t=f/n
    # A secure institutional building contains barred windows and a gate.
    c.rect(7,22,66,50,'N');c.rect(7,22,66,5,'D');c.rect(10,9,13,13,'T');c.rect(57,9,13,13,'T');c.rect(13,12,7,6,'D');c.rect(60,12,7,6,'D');c.rect(14,32,14,15,'K');c.rect(52,32,14,15,'K')
    for x in (17,23,55,61):c.rect(x,32,2,15,'W')
    c.rect(31,43,18,29,'D');d=round(5*sin(t*pi));c.rect(32+d,44,16,28,'N')
    for x in (35,40,45):c.rect(x+d,44,2,28,'K')
    c.outline();return c


def frame_prisoner(f,n):
    c=Canvas();t=f/n
    # A person is visible inside a barred institutional room.
    c.rect(8,7,64,66,'N');c.rect(13,12,54,56,'D');c.rect(28,20,24,23,'S');c.rect(28,20,24,6,'H');c.rect(33,31,4,3,'K');c.rect(44,31,4,3,'K');c.rect(36,38,8,2,'H');c.rect(23,43,34,25,'B');d=round(3*sin(t*2*pi));line(c,[(26,47),(20,44),(19,38+d)],'S',4);line(c,[(55,47),(61,44),(61,38-d)],'S',4)
    for x in (17,31,47,61):c.rect(x,12,4,56,'N')
    c.rect(13,12,54,4,'W');c.rect(13,64,54,4,'N');c.outline();return c


def frame_guilty(f,n):
    c=Canvas();t=f/n
    # A court reaches a guilty verdict; the illustration concerns legal judgment rather than identity.
    c.rect(9,7,62,66,'W');c.rect(9,7,62,9,'B');c.rect(17,21,46,3,'N');c.rect(17,28,37,3,'N');c.rect(17,35,44,3,'N');c.rect(17,46,46,20,'L');d=round(3*sin(t*2*pi));c.rect(21,51,10,10,'R');line(c,[(23,53),(29,59)],'W',2);line(c,[(29,53),(23,59)],'W',2);c.rect(36,52,22,3,'D');c.rect(36,59,17,2,'N');c.rect(56,44+d,8,5,'H');c.outline();return c


def frame_innocent(f,n):
    c=Canvas();t=f/n
    # A fictional court outcome releases an accused person without a conviction.
    c.rect(6,7,68,66,'L');c.rect(9,10,30,31,'W');c.rect(13,14,22,3,'N');c.rect(13,21,17,2,'N');line(c,[(15,31),(20,36),(31,25)],'G',3);c.rect(49,11,20,43,'D');c.rect(53,15,12,39,'N');c.rect(48,53,22,4,'T');x=52-round(24*min(1,t*1.35));c.rect(x-6,43,13,12,'E');c.rect(x-6,43,13,4,'h');c.rect(x-8,55,17,12,'G');p=round(2*sin(t*6*pi));line(c,[(x-3,67),(x-4+p,73)],'D',3);line(c,[(x+3,67),(x+4-p,73)],'D',3);c.outline();return c


def frame_ban(f,n):
    c=Canvas();t=f/n
    # A rule forbids bringing a drink into a specified space.
    poly(c,[(26,21),(54,21),(50,61),(30,61)],'C');c.rect(24,18,32,6,'N');line(c,[(40,18),(43,9),(53,9)],'D',3);d=round(2*sin(t*2*pi));from math import cos
    pts=[(40+round((33+d)*cos(a*pi/36)),40+round((33+d)*sin(a*pi/36))) for a in range(73)];line(c,pts,'R',5);line(c,[(16,16),(64,64)],'R',5);c.outline();return c

SOCIETY_JUSTICE={
 'crime':(frame_crime,'An investigator documents a damaged shop window as one example of a crime.'),
 'criminal':(frame_criminal,'A court outcome identifies a convicted fictional offender, without relying on appearance.'),
 'arrest':(frame_arrest,'A uniformed officer approaches a person and takes them into custody without depicted force.'),
 'prison':(frame_prison,'An institutional building has barred windows and a secure gate.'),
 'prisoner':(frame_prisoner,'A person is shown inside a barred institutional room.'),
 'guilty':(frame_guilty,'A fictional legal verdict establishes guilt.'),
 'innocent':(frame_innocent,'A fictional acquittal is represented by a favourable decision and departure.'),
 'ban':(frame_ban,'A prohibition symbol indicates that drinks are not allowed.'),
}
