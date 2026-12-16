"""Individually drawn concepts of organisation, preparation and arrangement."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_organised(f,n):
    c=Canvas();t=f/n
    # Desk organiser with separate compartments for different supplies.
    c.rect(6,23,68,49,'T');c.rect(10,27,60,40,'L')
    c.rect(30,27,4,40,'t');c.rect(48,27,4,40,'t')
    for i,col in enumerate(('R','B','G')):
        x=14+i*5;c.rect(x,10+i*3,4,46-i*3,col);poly(c,[(x,10+i*3),(x+2,5+i*3),(x+4,10+i*3)],'T')
    c.rect(37,34,8,27,'Y')
    for y in range(37,61,5):c.rect(37,y,4,1,'K')
    d=round(13*(1-min(1,t*2)));c.rect(55,37-d,12,24,'B');c.rect(57,40-d,8,4,'W')
    c.outline();return c


def frame_tidy(f,n):
    c=Canvas();t=f/n
    # A neatly made bed with pillows and straightened covers.
    c.rect(7,11,66,8,'T');c.rect(7,19,6,51,'t');c.rect(67,19,6,51,'t')
    c.rect(13,19,54,49,'W');c.rect(17,22,20,12,'L');c.rect(43,22,20,12,'L')
    y=39-round(4*min(1,t*2));c.rect(13,y,54,68-y,'B');c.rect(13,y,54,7,'C')
    line(c,[(18,y+11),(62,y+11)],'b',2);line(c,[(18,64),(62,64)],'b',2)
    if t>.5:
        d=round(2*sin(t*2*pi));line(c,[(28,49-d),(28,59+d)],'Y',2);line(c,[(23-d,54),(33+d,54)],'Y',2)
    c.outline();return c


def frame_prepared(f,n):
    c=Canvas();t=f/n
    # School supplies are packed into a backpack before leaving.
    poly(c,[(21,30),(26,22),(54,22),(59,30),(64,70),(16,70)],'P')
    c.rect(29,13,22,10,'p');c.rect(34,12,12,5,'N');c.rect(25,49,30,17,'p');c.rect(27,51,26,4,'Y')
    d=round(16*min(1,t*2));c.rect(26,3+d,12,27,'B');c.rect(29,7+d,6,3,'W')
    c.rect(44,5+d,10,26,'G');c.rect(46,8+d,6,4,'W')
    if t>.55:line(c,[(57,12),(62,18),(73,6)],'G',3)
    c.outline();return c


def frame_separate(f,n):
    c=Canvas();t=f/n
    # Two distinct jigsaw pieces pull apart, leaving a visible gap.
    d=round(9*min(1,t*2));x=14-d;z=42+d
    poly(c,[(x,23),(x+22,23),(x+22,33),(x+28,33),(x+28,45),(x+22,45),(x+22,57),(x,57)],'B')
    poly(c,[(z,23),(z+22,23),(z+22,57),(z,57),(z,45),(z+6,45),(z+6,33),(z,33)],'R')
    line(c,[(35,65),(12,65)],'O',3);poly(c,[(16,60),(7,65),(16,70)],'O')
    line(c,[(45,65),(68,65)],'O',3);poly(c,[(64,60),(73,65),(64,70)],'O')
    c.outline();return c


def frame_missing(f,n):
    c=Canvas();t=f/n
    # A tray contains three matching objects and one clearly empty compartment.
    c.rect(5,16,70,53,'T');c.rect(9,20,62,45,'L')
    for y in (22,44):
        for x in (11,42):
            c.rect(x,y,27,19,'t');c.rect(x+2,y+2,23,15,'W')
    for x,y in ((24,31),(55,31),(24,53)):
        poly(c,[(x-7,y-5),(x-4,y-8),(x+4,y-8),(x+7,y-5),(x+7,y+5),(x+4,y+8),(x-4,y+8),(x-7,y+5)],'R')
        c.rect(x-4,y-5,4,3,'M')
    d=round(2*sin(t*2*pi));line(c,[(48,53-d),(48,60),(63,60),(63,47),(48,47)],'O',2)
    c.outline();return c


def frame_following(f,n):
    c=Canvas();t=f/n
    # A calendar marker moves from one day to the following day.
    c.rect(7,12,66,59,'W');c.rect(7,12,66,10,'B');c.rect(19,5,5,14,'D');c.rect(56,5,5,14,'D')
    for i in range(7):
        for j in range(4):c.rect(11+i*9,28+j*10,6,7,'N')
    c.rect(29,38,7,8,'B');c.rect(38,38,7,8,'G')
    x=30+round(9*min(1,t*2));line(c,[(x,53),(x,65)],'O',2);poly(c,[(x-5,54),(x+5,54),(x,47)],'O')
    c.outline();return c


def frame_repeated(f,n):
    c=Canvas();t=f/n
    # Identical ink stamps appear one after another across a page.
    c.rect(5,39,70,34,'W')
    for i in range(min(4,int(t*5))):
        x=10+i*16;c.rect(x,51,12,13,'B');c.rect(x+3,54,6,7,'W')
    x=10+min(3,int(t*5))*16;y=12+round(17*abs(sin(t*5*pi)))
    c.rect(x+2,y,9,10,'T');c.rect(x-2,y+10,17,8,'t');c.rect(x-2,y+18,17,4,'D')
    c.outline();return c


def frame_practical(f,n):
    c=Canvas();t=f/n
    # A useful folding step stool opens into a stable support.
    c.rect(15,13,50,10,'B');c.rect(19,15,42,4,'C')
    d=round(14*min(1,t*2));line(c,[(24,23),(24-d,65)],'D',6);line(c,[(56,23),(56+d,65)],'D',6)
    line(c,[(24-d//2,44),(56+d//2,44)],'N',5)
    c.rect(15-d,65,17,5,'b');c.rect(48+d,65,17,5,'b')
    if t>.6:line(c,[(29,31),(36,38),(48,26)],'G',3)
    c.outline();return c

ORDER={
 'organised':(frame_organised,'Different supplies occupy their own compartments in a desk organiser.'),
 'tidy':(frame_tidy,'A bed is neatly made with straight covers and arranged pillows.'),
 'prepared':(frame_prepared,'School materials are packed into a backpack before leaving.'),
 'separate':(frame_separate,'Two matching puzzle pieces move apart, leaving a clear gap.'),
 'missing':(frame_missing,'One compartment in a tray is empty while all others contain matching objects.'),
 'following':(frame_following,'A calendar marker advances to the next day.'),
 'repeated':(frame_repeated,'An ink stamp leaves the same impression several times in a row.'),
 'practical':(frame_practical,'A compact folding stool opens into a useful stable support.'),
}
