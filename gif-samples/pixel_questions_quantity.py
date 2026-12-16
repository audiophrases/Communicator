"""Individually authored question concepts with distinct visual subjects and meaningful motion."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def question(c,x,y):
    line(c,[(x,y+5),(x,y+2),(x+3,y),(x+9,y),(x+12,y+3),(x+12,y+7),(x+6,y+12),(x+6,y+16)],'P',4)
    c.rect(x+4,y+21,5,5,'P')


def frame_how_far(f,n):
    c=Canvas();t=f/n
    # Distance between two landmarks is measured along a horizontal route.
    c.rect(6,23,19,23,'T');poly(c,[(3,23),(15,12),(28,23)],'R');c.rect(12,33,7,13,'D')
    c.rect(57,17,17,29,'B');c.rect(61,22,9,7,'C');c.rect(62,34,7,12,'W')
    c.rect(5,48,70,6,'N')
    d=round(37*min(1,t*1.7));line(c,[(17,65),(17+d,65)],'O',3)
    poly(c,[(20,60),(11,65),(20,70)],'O');poly(c,[(14+d,60),(23+d,65),(14+d,70)],'O')
    question(c,34,6);c.outline();return c


def frame_how_long(f,n):
    c=Canvas();t=f/n
    # An hourglass measures the duration of an activity.
    c.rect(8,7,43,7,'T');c.rect(8,66,43,7,'T')
    poly(c,[(13,14),(46,14),(43,27),(34,37),(34,43),(43,53),(46,66),(13,66),(16,53),(25,43),(25,37),(16,27)],'C')
    poly(c,[(18,20),(41,20),(30,35)],'Y')
    h=round(10*t);poly(c,[(17,65),(30,63-h),(42,65)],'Y')
    y=40+round(20*t);c.rect(29,y,3,4,'O')
    question(c,59,25);c.outline();return c


def frame_how_many(f,n):
    c=Canvas();t=f/n
    # Separate apples are counted one by one, distinguishing countable quantity.
    for i,(x,y) in enumerate(((15,18),(38,18),(15,44),(38,44),(26,65))):
        poly(c,[(x-8,y-4),(x-4,y-8),(x,y-6),(x+5,y-8),(x+9,y-3),(x+8,y+5),(x+3,y+10),(x-4,y+10),(x-8,y+5)],'R')
        c.rect(x,y-12,3,6,'H');poly(c,[(x+2,y-9),(x+9,y-12),(x+8,y-7)],'G')
        if i==int(t*5):c.rect(x-5,y-3,4,4,'L')
    question(c,59,25);c.outline();return c


def frame_how_much(f,n):
    c=Canvas();t=f/n
    # A measuring jug shows an uncertain volume of liquid, not a count of items.
    poly(c,[(7,14),(49,14),(44,69),(15,69)],'C')
    line(c,[(49,22),(55,22),(59,31),(57,43),(47,47)],'C',5)
    poly(c,[(12,19),(44,19),(40,64),(19,64)],'W')
    d=round(4*sin(t*2*pi));poly(c,[(15,37+d),(42,37+d),(40,64),(19,64)],'B')
    for y in range(25,62,7):c.rect(37,y,7,2,'D')
    question(c,62,9);c.outline();return c


def frame_how_often(f,n):
    c=Canvas();t=f/n
    # Activity marks recur across a weekly calendar, raising a frequency question.
    c.rect(5,16,70,57,'W');c.rect(5,16,70,10,'B');c.rect(17,9,5,14,'D');c.rect(58,9,5,14,'D')
    for j in range(4):
        for i in range(7):c.rect(9+i*9,31+j*9,6,6,'N')
    for i,(x,y) in enumerate(((9,31),(36,31),(63,31),(18,49),(45,49))):
        if i<=int(t*5):c.rect(x,y,6,6,'G')
    question(c,34,3);c.outline();return c


def frame_what_time(f,n):
    c=Canvas();t=f/n
    # A clock face and moving hands ask for the time of day.
    x,y=31,42
    poly(c,[(x+round(26*cos(i*pi/12)),y+round(26*sin(i*pi/12))) for i in range(24)],'B')
    poly(c,[(x+round(21*cos(i*pi/12)),y+round(21*sin(i*pi/12))) for i in range(24)],'W')
    for a in range(12):
        q=a*pi/6;c.rect(x+round(17*sin(q))-1,y-round(17*cos(q))-1,3,3,'D')
    line(c,[(x,y),(x+10,y-5)],'K',3)
    a=t*2*pi;line(c,[(x,y),(x+round(14*sin(a)),y-round(14*cos(a)))],'R',2)
    question(c,62,7);c.outline();return c


def frame_which(f,n):
    c=Canvas();t=f/n
    # Three different choices; the selection pointer considers each in turn.
    c.rect(5,40,20,20,'B');c.rect(8,43,14,4,'C')
    poly(c,[(40,36),(51,56),(47,64),(33,64),(29,56)],'G')
    poly(c,[(64,38),(75,47),(75,57),(64,66),(53,57),(53,47)],'R')
    x=(15,40,64)[int(t*3)];poly(c,[(x-4,26),(x+4,26),(x+4,30),(x+8,30),(x,38),(x-8,30),(x-4,30)],'O')
    question(c,34,3);c.outline();return c


def frame_whose(f,n):
    c=Canvas();t=f/n
    # An unclaimed backpack lies between two possible owners.
    for x,col,hair in ((17,'B','H'),(63,'G','h')):
        poly(c,[(x-8,13),(x+8,13),(x+12,21),(x+10,31),(x+5,35),(x-5,35),(x-10,31),(x-12,21)],'S')
        c.rect(x-9,13,18,6,hair);c.rect(x-5,23,3,3,'K');c.rect(x+3,23,3,3,'K');c.rect(x-11,35,22,15,col)
    poly(c,[(30,49),(34,43),(46,43),(50,49),(53,73),(27,73)],'P');c.rect(35,39,10,5,'p');c.rect(32,61,16,8,'p');c.rect(34,62,12,2,'Y')
    d=round(2*sin(t*2*pi));line(c,[(29,52),(22,49-d)],'O',2);line(c,[(51,52),(58,49+d)],'O',2)
    question(c,34,6);c.outline();return c

QUESTION_QUANTITY={
 'how far':(frame_how_far,'Two landmarks and a measuring arrow establish an unknown distance.'),
 'how long':(frame_how_long,'An hourglass measures an unknown duration.'),
 'how many':(frame_how_many,'Separate apples are counted one by one.'),
 'how much':(frame_how_much,'A measuring jug asks about the quantity of a continuous liquid.'),
 'how often':(frame_how_often,'Recurring activity marks on a calendar establish a question of frequency.'),
 'what time':(frame_what_time,'A clock face establishes a question about the time of day.'),
 'which':(frame_which,'A pointer considers three distinct possible choices.'),
 'whose':(frame_whose,'An unclaimed backpack lies between two possible owners.'),
}
