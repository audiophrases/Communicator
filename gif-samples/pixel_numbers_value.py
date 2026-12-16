"""Individual illustrations of affordability, expenditure, investment and value. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_afford(f,n):
    c=Canvas();t=f/n
    # A wallet contains enough money to meet the price of a bicycle.
    for x in (49,66):
        line(c,[(x+round(8*cos(a*pi/16)),29+round(8*sin(a*pi/16))) for a in range(33)],'D',2)
    line(c,[(49,29),(55,16),(62,29),(49,29),(61,16),(66,29)],'B',2);line(c,[(61,16),(61,10),(67,10)],'D',2);c.rect(51,14,9,3,'D');c.rect(45,40,28,17,'Y');digit(c,49,44,2,'D',2);digit(c,60,44,0,'D',2);c.rect(5,32,31,34,'H');c.rect(8,38,25,24,'T');d=round(8*min(1,t*1.35));c.rect(9,24-d,23,20,'G');digit(c,13,28-d,3,'W',1);digit(c,22,28-d,0,'W',1);c.rect(8,40,26,22,'T');
    if t>.6:line(c,[(45,66),(53,72),(70,60)],'G',4)
    c.outline();return c


def frame_spending(f,n):
    c=Canvas();t=f/n
    # Money leaves a purse in successive purchases, reducing available funds.
    poly(c,[(6,29),(12,17),(32,17),(39,29),(36,68),(9,68)],'P');c.rect(12,14,21,6,'N');c.rect(20,10,5,6,'Y');c.rect(45,16,27,17,'T');c.rect(54,16,5,17,'L');c.rect(45,42,27,24,'B');c.rect(48,46,21,12,'C')
    for i in range(3):
        u=min(1,max(0,t*2.6-i*.55));x=23+round(29*u);y=37+i*8-round(10*sin(u*pi));c.rect(x-4,y-3,9,7,'Y');c.rect(x-2,y-2,5,4,'O')
    c.outline();return c


def frame_invest(f,n):
    c=Canvas();t=f/n
    # An initial contribution is followed by a changing investment value, which can fall as well as rise.
    c.rect(6,43,23,24,'G');c.rect(9,47,17,16,'L');digit(c,12,51,1,'D',2);c.rect(36,8,38,59,'W');line(c,[(41,15),(41,60),(70,60)],'D',2);pts=[(42,53),(48,42),(54,48),(61,27),(69,20)];k=min(4,int(t*5));
    if k>0:line(c,pts[:k+1],'B',3)
    x,y=pts[k];c.rect(x-2,y-2,5,5,'O');poly(c,[(27,29),(38,29),(38,25),(45,33),(38,41),(38,37),(27,37)],'Y');c.outline();return c


def frame_luxury(f,n):
    c=Canvas();t=f/n
    # An ornate gemstone necklace rests inside a velvet presentation case.
    c.rect(5,10,70,62,'p');c.rect(9,14,62,54,'P');line(c,[(17,21),(20,38),(28,50),(40,57),(52,50),(60,38),(63,21)],'Y',4)
    for x,y in ((17,23),(22,40),(30,51),(50,51),(58,40),(63,23)):c.rect(x-2,y-2,5,5,'O')
    poly(c,[(40,45),(49,53),(40,66),(31,53)],'C');poly(c,[(40,45),(40,66),(31,53)],'B');d=round(3*sin(t*2*pi));line(c,[(54,17+d),(54,29+d)],'W',2);line(c,[(48,23+d),(60,23+d)],'W',2);c.outline();return c


def frame_valuable(f,n):
    c=Canvas();t=f/n
    # A precious gemstone is secured inside a protective safe.
    c.rect(7,11,66,61,'D');c.rect(12,16,56,51,'N');c.rect(16,20,43,42,'K');poly(c,[(25,31),(49,31),(55,40),(37,58),(19,40)],'C');poly(c,[(25,31),(37,58),(19,40)],'B');line(c,[(25,31),(37,40),(49,31)],'W',2);c.rect(62,30,7,17,'D');d=round(13*min(1,t*1.35));c.rect(11,17,d,48,'N');c.rect(11+d,33,3,13,'Y');c.outline();return c


def frame_value(f,n):
    c=Canvas();t=f/n
    # The same monetary value is represented by five coins or a single five-unit note.
    c.rect(7,8,66,26,'G');c.rect(11,12,58,18,'L');digit(c,34,13,5,'D',3);c.rect(31,39,18,3,'D');c.rect(31,45,18,3,'D');k=min(4,int(t*5))
    for i in range(5):
        x=12+i*14;y=62;poly(c,[(x+round(6*cos(a*pi/16)),y+round(10*sin(a*pi/16))) for a in range(32)],'O');c.rect(x-4,y-6,9,12,'Y');digit(c,x-1,y-3,1,'H',1)
        if i==k:c.rect(x-3,74,7,2,'G')
    c.outline();return c


def frame_worth(f,n):
    c=Canvas();t=f/n
    # An appraiser compares an antique object with its estimated monetary worth.
    c.rect(7,59,31,8,'H');poly(c,[(18,13),(29,13),(28,22),(35,35),(35,48),(28,59),(19,59),(11,48),(11,35),(19,22)],'P');c.rect(17,11,13,4,'Y');line(c,[(14,37),(23,31),(32,37),(23,43),(14,37)],'Y',2);c.rect(43,15,30,50,'W');c.rect(43,15,30,7,'B');digit(c,49,28,8,'D',2);digit(c,58,28,0,'D',2);c.rect(48,45,20,3,'N');c.rect(48,52,16,2,'N');d=round(3*sin(t*2*pi));line(c,[(49,60+d),(54,64+d),(65,56+d)],'G',2);c.outline();return c

NUMBERS_VALUE={
 'afford':(frame_afford,'A wallet containing thirty monetary units can cover a bicycle priced at twenty.'),
 'spending':(frame_spending,'Money leaves a purse in successive purchases.'),
 'invest':(frame_invest,'A contribution is associated with an investment chart that fluctuates, illustrating possible changes in value rather than guaranteed returns.'),
 'luxury':(frame_luxury,'An ornate gemstone necklace is displayed in a velvet presentation case.'),
 'valuable':(frame_valuable,'A precious gemstone is protected inside a safe.'),
 'value':(frame_value,'A five-unit banknote has the same monetary value as five one-unit coins.'),
 'worth':(frame_worth,'An antique vase is appraised at an estimated monetary amount.'),
}
