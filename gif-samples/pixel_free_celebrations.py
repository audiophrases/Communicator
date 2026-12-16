"""Individually authored celebrations and social occasions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_celebrate(f,n):
    c=Canvas();t=f/n
    # Two people raise their arms in celebration around a completed achievement.
    for i,(x,col,skin,hair) in enumerate(((20,'B','E','h'),(60,'P','S','A'))):
        c.rect(x-7,29,15,16,skin);c.rect(x-7,29,15,5,hair);c.rect(x-4,36,2,2,'D');c.rect(x+3,36,2,2,'D');line(c,[(x-4,41),(x,43),(x+4,41)],'H',1);c.rect(x-10,45,21,21,col);d=round(4*sin(t*2*pi+i));line(c,[(x-10,48),(x-15,37),(x-16,24+d)],skin,5);line(c,[(x+10,48),(x+15,37),(x+16,24-d)],skin,5)
    c.rect(31,8,18,18,'G');line(c,[(35,16),(39,21),(46,12)],'W',3)
    for i,(x,y,col) in enumerate(((8,9,'Y'),(24,7,'R'),(55,7,'C'),(70,13,'M'),(39,31,'O'))):c.rect(x,y+round(4*sin(t*2*pi+i)),4,4,col)
    c.outline();return c


def frame_celebration(f,n):
    c=Canvas();t=f/n
    # A decorated party table is surrounded by guests, balloons and a cake.
    c.rect(5,5,70,69,'L');line(c,[(7,8),(40,16),(73,8)],'H',1)
    for i,x in enumerate(range(10,70,10)):
        y=9+round(7*(1-abs(x-40)/40));poly(c,[(x,y),(x+8,y),(x+4,y+9)],('R','B','Y','G')[i%4])
    for x,col,skin in ((16,'P','S'),(40,'B','E'),(64,'G','S')):
        c.rect(x-5,25,11,12,skin);c.rect(x-5,25,11,4,'H');c.rect(x-7,37,15,18,col)
    c.rect(8,53,64,16,'T');c.rect(12,69,4,5,'H');c.rect(64,69,4,5,'H');c.rect(28,45,24,12,'M');c.rect(28,45,24,4,'W');c.rect(32,40,16,5,'M');c.rect(38,32,3,9,'B');d=round(2*sin(t*4*pi));poly(c,[(37,32),(40,25+d),(43,32)],'Y');c.outline();return c


def frame_ceremony(f,n):
    c=Canvas();t=f/n
    # A formal ceremony includes an official, a lectern and a seated audience.
    c.rect(5,5,70,69,'L');c.rect(5,49,70,6,'H');c.rect(9,8,4,38,'N');poly(c,[(13,9),(31,9),(31,23),(13,23)],'B');c.rect(67,8,4,38,'N');poly(c,[(49,9),(67,9),(67,23),(49,23)],'G');c.rect(34,11,12,15,'E');c.rect(34,11,12,4,'h');c.rect(30,26,20,20,'D');c.rect(28,34,24,15,'T');c.rect(26,31,28,5,'H');d=round(3*sin(t*2*pi));line(c,[(49,29),(56,21+d)],'E',3)
    for x,col in ((13,'B'),(31,'P'),(49,'G'),(67,'R')):
        c.rect(x-4,58,9,9,'S');c.rect(x-4,58,9,3,'H');c.rect(x-6,67,13,7,col)
    c.outline();return c


def frame_event(f,n):
    c=Canvas();t=f/n
    # An event ticket leads to a gathering at the marked date and venue.
    c.rect(7,7,30,31,'W');c.rect(7,7,30,7,'R');c.rect(11,19,22,15,'N');c.rect(16,23,12,8,'Y');c.rect(42,8,31,29,'B');poly(c,[(42,37),(57,18),(73,37)],'P');c.rect(47,30,21,7,'Y');c.rect(5,45,70,29,'L');k=min(5,int(t*7))
    for i,x in enumerate((12,23,34,45,56,67)):
        c.rect(x-3,51,7,8,'E' if i%2 else 'S');c.rect(x-3,51,7,2,'H');c.rect(x-4,59,9,12,'B' if i<=k else 'N')
    c.outline();return c


def frame_decorate(f,n):
    c=Canvas();t=f/n
    # A room becomes decorated as ornaments and bunting are added to its walls.
    c.rect(6,7,68,66,'L');c.rect(6,61,68,12,'T');c.rect(14,32,22,29,'B');c.rect(17,35,16,16,'C');c.rect(47,43,18,18,'H');c.rect(45,41,22,4,'T');line(c,[(11,11),(40,21),(69,11)],'H',2)
    for i,x in enumerate((13,23,33,43,53,63)):
        if t>.07+i*.1:
            y=12+round(8*(1-abs(x-40)/30));poly(c,[(x-3,y),(x+5,y),(x+1,y+10)],('R','G','P','B','Y','O')[i])
    if t>.55:c.rect(48,24,14,13,'P');c.rect(51,27,8,7,'Y')
    c.outline();return c


def frame_surprise(f,n):
    c=Canvas();t=f/n
    # A recipient discovers an unexpected gift as a box opens.
    c.rect(10,12,21,22,'S');c.rect(10,12,21,6,'A');c.rect(14,21,4,4,'D');c.rect(24,21,4,4,'D');u=min(1,max(0,(t-.15)*1.7));h=2+round(6*u);c.rect(18,28,7,h,'r');c.rect(7,34,28,34,'B');c.rect(39,46,32,25,'P');c.rect(52,46,6,25,'Y');d=round(17*u);c.rect(37,39-d,36,9,'P');c.rect(52,39-d,6,9,'Y');line(c,[(55,39-d),(46,31-d),(55,34-d),(64,31-d),(55,39-d)],'Y',2)
    if u>.6:
        for x,y in ((40,14),(65,10),(70,29)):c.rect(x-1,y-4,3,9,'O');c.rect(x-4,y-1,9,3,'O')
    c.outline();return c

FREE_CELEBRATIONS={
 'celebrate':(frame_celebrate,'Two people raise their arms in response to a successful achievement.'),
 'celebration':(frame_celebration,'A decorated party table, guests and a candle-topped cake depict a celebration.'),
 'ceremony':(frame_ceremony,'An official addresses an audience at a formal ceremony.'),
 'event':(frame_event,'A marked date, venue and gathering represent an organized event.'),
 'decorate':(frame_decorate,'Bunting and ornaments are progressively added to a room.'),
 'surprise':(frame_surprise,'A gift box opens unexpectedly and its recipient reacts with surprise.'),
}
