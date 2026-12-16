"""Individually drawn printed publications, personal information and sound concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_magazine(f,n):
    c=Canvas();t=f/n
    c.rect(12,7,56,66,'D');c.rect(15,9,50,62,'P');c.rect(19,13,42,8,'W');c.rect(19,25,42,29,'L');c.rect(34,28,15,14,'S');c.rect(34,28,15,4,'H');c.rect(37,34,3,3,'K');c.rect(44,34,3,3,'K');poly(c,[(34,42),(49,42),(57,54),(26,54)],'B');c.rect(19,58,26,3,'W');c.rect(19,64,35,2,'W');d=round(4*sin(t*pi));poly(c,[(60,60),(67,60-d),(67,70),(60,70)],'N');c.outline();return c


def frame_newspaper(f,n):
    c=Canvas();t=f/n
    poly(c,[(7,9),(72,9),(72,65),(65,73),(15,73),(7,65)],'N');c.rect(10,12,59,53,'W');c.rect(14,15,51,7,'D');c.rect(14,25,51,2,'N');c.rect(14,30,22,17,'C');poly(c,[(14,45),(24,34),(36,45)],'G')
    for i,w in enumerate((24,23,19,24)):c.rect(40,30+i*5,w,2,'D')
    for y in (51,56,61):c.rect(14,y,22,2,'N');c.rect(40,y,24,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(12,67+d),(65,67+d)],'D',1);c.outline();return c


def frame_news(f,n):
    c=Canvas();t=f/n
    # A television news presenter reports an event beside a picture and moving ticker.
    c.rect(5,8,70,57,'D');c.rect(9,12,62,49,'B');c.rect(13,16,30,37,'C');c.rect(21,19,16,17,'E');c.rect(21,19,16,5,'h');c.rect(24,27,3,3,'K');c.rect(31,27,3,3,'K');d=round(2*abs(sin(t*4*pi)));c.rect(26,32,7,2+d,'K');poly(c,[(21,36),(37,36),(43,49),(15,49)],'P')
    c.rect(46,16,21,24,'L');c.rect(49,25,15,10,'T');poly(c,[(47,25),(56,18),(66,25)],'R');c.rect(12,52,56,6,'R');x=14+round(20*t);c.rect(x,54,30,2,'W');c.rect(28,65,24,5,'N');c.outline();return c


def frame_channel(f,n):
    c=Canvas();t=f/n
    # A television changes between three clearly different broadcast channels.
    c.rect(5,7,70,50,'D');c.rect(9,11,62,42,'B');i=min(2,int(t*3))
    if i==0:
        c.rect(12,14,56,36,'G');line(c,[(40,14),(40,50)],'W',1);c.rect(35,28,10,10,'W');c.rect(38,31,4,4,'D')
    elif i==1:
        c.rect(12,14,56,36,'P');poly(c,[(36,22),(49,31),(36,40)],'Y');c.rect(20,24,8,13,'M')
    else:
        c.rect(12,14,56,36,'C');c.rect(30,18,20,19,'S');c.rect(30,18,20,5,'H');c.rect(34,27,4,3,'K');c.rect(43,27,4,3,'K');c.rect(25,37,30,13,'B')
    c.rect(12,14,9,9,'D')
    for j in range(i+1):c.rect(14+j*2,16,1,5,'W')
    c.rect(27,57,26,5,'N');c.rect(56,60,15,15,'N');c.rect(60,63,7,4,'R');c.rect(60,69,3,3,'D');c.rect(64,69,3,3,'D');c.outline();return c


def frame_profile(f,n):
    c=Canvas();t=f/n
    c.rect(7,6,66,68,'N');c.rect(10,9,60,62,'W');c.rect(10,9,60,9,'B');c.rect(15,23,24,30,'C');c.rect(21,25,13,13,'S');c.rect(21,25,13,4,'A');c.rect(24,32,3,3,'K');c.rect(30,32,3,3,'K');poly(c,[(21,38),(34,38),(38,50),(17,50)],'P');c.rect(44,25,21,5,'D');c.rect(44,34,18,3,'N');c.rect(44,41,20,2,'N');c.rect(44,48,13,2,'N');c.rect(15,58,50,7,'L');c.rect(19,60,20,3,'B');d=round(2*sin(t*2*pi));c.rect(57,60+d,5,3,'G');c.outline();return c


def frame_name(f,n):
    c=Canvas();t=f/n
    # A named identity badge shows a portrait and a prominent example name.
    line(c,[(19,5),(40,21),(61,5)],'B',5);c.rect(35,17,10,9,'D');c.rect(5,25,70,45,'N');c.rect(8,28,64,39,'W');c.rect(12,32,20,30,'C');c.rect(17,35,10,11,'E');c.rect(17,35,10,3,'h');c.rect(15,46,14,12,'G')
    # Example name ANA, not a translation of the target word.
    for x in (37,57):line(c,[(x,53),(x,40),(x+3,36),(x+6,40),(x+6,53)],'D',2);line(c,[(x,46),(x+6,46)],'D',2)
    line(c,[(47,53),(47,36),(53,53),(53,36)],'D',2)
    d=round(2*sin(t*2*pi));c.rect(36,58+d,29,3,'O');c.outline();return c


def frame_address(f,n):
    c=Canvas();t=f/n
    c.rect(5,28,70,46,'T');c.rect(8,31,64,40,'L');line(c,[(8,70),(29,48),(51,48),(72,70)],'T',2);c.rect(57,35,11,12,'P');c.rect(59,37,7,8,'M');c.rect(24,52,32,3,'D');c.rect(24,58,26,2,'D');c.rect(24,63,20,2,'D')
    # The envelope address corresponds to a particular house and map pin.
    c.rect(12,15,23,19,'T');poly(c,[(8,15),(24,4),(39,15)],'R');c.rect(22,22,7,12,'H');c.rect(15,19,5,5,'B');d=round(2*sin(t*2*pi));poly(c,[(53,5+d),(63,5+d),(69,11+d),(69,19+d),(58,31+d),(47,19+d),(47,11+d)],'R');c.rect(54,10+d,8,8,'W');c.outline();return c


def frame_sound(f,n):
    c=Canvas();t=f/n
    # A vibrating tuning fork makes sound waves in the surrounding air.
    d=round(2*sin(t*8*pi));line(c,[(25+d,8),(25+d,34),(30,43),(40,46),(50,43),(55-d,34),(55-d,8)],'D',7);line(c,[(25+d,8),(25+d,34),(30,43),(40,46),(50,43),(55-d,34),(55-d,8)],'N',4);c.rect(37,46,7,27,'D');c.rect(39,48,2,23,'W')
    for i,r in enumerate((10,17,24)):
        cl='B' if int(t*6)%3>=i else 'C'
        line(c,[(25-round(r*cos(a*pi/24)),20+round(r*sin(a*pi/24))) for a in range(-5,6)],cl,2);line(c,[(55+round(r*cos(a*pi/24)),20+round(r*sin(a*pi/24))) for a in range(-5,6)],cl,2)
    c.outline();return c

THINGS_PUBLICATIONS={
 'magazine':(frame_magazine,'A colorful magazine cover combines a prominent headline, portrait and article teasers.'),
 'newspaper':(frame_newspaper,'A folded printed newspaper contains a masthead, news photograph and columns of text.'),
 'news':(frame_news,'A television presenter reports an event with an inset picture and scrolling ticker.'),
 'channel':(frame_channel,'A television switches among sports, entertainment and news broadcasts.'),
 'profile':(frame_profile,'A personal profile page displays a portrait and accompanying information.'),
 'name':(frame_name,'An identity badge displays a portrait and the example personal name ANA.'),
 'address':(frame_address,'A postal envelope contains address lines corresponding to a particular house.'),
 'sound':(frame_sound,'A vibrating tuning fork produces expanding sound waves.'),
}
