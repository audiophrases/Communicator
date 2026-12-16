"""Individually authored social roles and personal relationships. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_friend(f,n):
    c=Canvas();t=f/n
    # A friend shares an umbrella with another person in the rain.
    for i,x in enumerate((21,57)):
        skin=('E','S')[i];col=('B','G')[i]
        c.rect(x-8,32,17,17,skin);c.rect(x-8,32,17,5,('h','A')[i]);c.rect(x-4,41,3,3,'K');c.rect(x+3,41,3,3,'K')
        c.rect(x-11,49,23,23,col);line(c,[(x-4,45),(x,47),(x+4,45)],'K',1)
    poly(c,[(5,27),(10,15),(24,7),(39,4),(55,7),(69,15),(75,27),(58,23),(39,27),(21,23)],'R')
    line(c,[(39,8),(39,60),(34,64),(30,60)],'D',3);line(c,[(27,54),(39,52)],'E',5)
    for i,x in enumerate((5,73)):
        y=31+int((t*32+i*12)%30);line(c,[(x,y),(x-2,y+7)],'C',2)
    c.outline();return c


def frame_boyfriend(f,n):
    c=Canvas();t=f/n
    # A romantic partner offers his partner a flower; he is explicitly identified.
    poly(c,[(12,13),(31,13),(39,21),(39,35),(31,42),(12,42),(4,35),(4,21)],'E');c.rect(8,13,27,6,'h')
    c.rect(13,27,4,4,'K');c.rect(27,27,4,4,'K');line(c,[(13,35),(21,38),(29,35)],'K',2);c.rect(7,42,30,31,'B')
    c.rect(50,13,24,32,'A');c.rect(54,18,16,23,'S');c.rect(56,27,3,3,'K');c.rect(65,27,3,3,'K');c.rect(47,45,29,28,'P')
    d=round(8*min(1,t*1.7));line(c,[(32,50),(36+d,56)],'E',6);line(c,[(36+d,58),(39+d,35)],'G',3)
    for dx,dy in ((-4,0),(4,0),(0,-4),(0,4)):c.rect(36+d+dx,31+dy,7,7,'M')
    c.rect(37+d,32,5,5,'Y');poly(c,[(16,2),(27,2),(27,6),(32,6),(21,13),(11,6),(16,6)],'O')
    c.outline();return c


def frame_girlfriend(f,n):
    c=Canvas();t=f/n
    # A woman shares a small romantic gift with her partner; she is explicitly identified.
    c.rect(6,12,30,34,'H');c.rect(12,18,19,24,'S');c.rect(15,27,4,4,'K');c.rect(25,27,3,4,'K');line(c,[(15,36),(21,39),(28,36)],'K',2);c.rect(7,46,29,26,'G')
    poly(c,[(53,17),(68,17),(75,24),(75,36),(68,43),(53,43),(46,36),(46,24)],'E');c.rect(49,17,23,6,'h');c.rect(54,29,4,4,'K');c.rect(65,29,4,4,'K');c.rect(48,43,27,29,'B')
    d=round(9*min(1,t*1.6));x=29+d;c.rect(x,51,14,13,'R');c.rect(x+5,51,4,13,'Y');c.rect(x-2,49,18,5,'M');line(c,[(30,48),(x,58)],'S',5);line(c,[(53,49),(x+14,58)],'E',5)
    poly(c,[(16,2),(26,2),(26,6),(31,6),(21,13),(11,6),(16,6)],'O');c.outline();return c


def frame_husband(f,n):
    c=Canvas();t=f/n
    # A married man is identified beside his spouse, both wearing wedding bands.
    poly(c,[(11,9),(33,9),(41,17),(41,34),(33,42),(11,42),(3,34),(3,17)],'E');c.rect(7,9,30,7,'h');c.rect(13,25,4,4,'K');c.rect(28,25,4,4,'K');line(c,[(14,34),(22,38),(30,34)],'K',2);c.rect(6,42,33,30,'B')
    c.rect(50,10,24,35,'A');c.rect(54,17,16,24,'S');c.rect(57,27,3,3,'K');c.rect(65,27,3,3,'K');c.rect(47,45,29,27,'P')
    line(c,[(31,48),(38,56),(43,56)],'E',6);line(c,[(52,49),(48,57),(43,56)],'S',6)
    c.rect(37,53,4,6,'Y');c.rect(46,54,4,6,'Y');d=round(2*sin(t*2*pi));line(c,[(39,46-d),(39,42-d)],'O',2)
    poly(c,[(47,6),(47,11),(42,11),(34,5),(42,1),(42,6)],'O');c.outline();return c


def frame_wife(f,n):
    c=Canvas();t=f/n
    # A married woman is identified by the portrait and shared wedding-ring context.
    poly(c,[(10,10),(33,10),(41,19),(41,42),(33,48),(10,48),(3,39),(3,19)],'h');c.rect(10,18,24,24,'E');c.rect(15,28,4,4,'K');c.rect(27,28,4,4,'K');line(c,[(15,36),(22,40),(29,36)],'K',2);c.rect(6,48,33,24,'G')
    poly(c,[(53,11),(67,11),(75,19),(75,33),(67,41),(53,41),(45,33),(45,19)],'S');c.rect(49,11,22,6,'H');c.rect(54,26,4,4,'K');c.rect(64,26,4,4,'K');c.rect(47,41,27,31,'B')
    for x in (34,48):line(c,[(x+round(9*cos(i*pi/8)),59+round(7*sin(i*pi/8))) for i in range(17)],'Y',4)
    d=round(2*sin(t*2*pi));poly(c,[(46+d,4),(46+d,8),(40+d,8),(33+d,15),(39+d,4)],'O');c.outline();return c


def frame_partner(f,n):
    c=Canvas();t=f/n
    # Two equal partners fit the two halves of a heart together.
    for x,col,skin,hair in ((18,'G','E','h'),(62,'B','S','H')):
        c.rect(x-9,8,19,19,skin);c.rect(x-9,8,19,6,hair);c.rect(x-5,18,3,3,'K');c.rect(x+3,18,3,3,'K');c.rect(x-12,27,25,22,col)
    d=round(10*(1-min(1,t*1.7)));poly(c,[(40-d,41),(31-d,33),(22-d,38),(22-d,48),(40-d,67)],'R')
    poly(c,[(40+d,41),(49+d,33),(58+d,38),(58+d,48),(40+d,67)],'M')
    line(c,[(24,34),(30-d,44)],'E',5);line(c,[(56,34),(50+d,44)],'S',5);c.outline();return c


def frame_enemy(f,n):
    c=Canvas();t=f/n
    # Two hostile opponents face one another with a clear disagreement symbol, without violence.
    for x,col,skin,hair in ((18,'R','S','A'),(62,'B','E','h')):
        c.rect(x-10,15,21,24,skin);c.rect(x-10,15,21,6,hair);c.rect(x-6,28,4,4,'K');c.rect(x+3,28,4,4,'K');line(c,[(x-7,24),(x-2,27)],'K',2);line(c,[(x+2,27),(x+8,24)],'K',2);line(c,[(x-5,36),(x,33),(x+5,36)],'K',2);c.rect(x-12,39,25,32,col)
    d=round(3*sin(t*2*pi));poly(c,[(41,8+d),(31,30+d),(40,30+d),(35,50+d),(51,25+d),(42,25+d)],'Y')
    line(c,[(29,52),(18,58)],'S',6);line(c,[(51,52),(62,58)],'E',6);c.outline();return c


def frame_wedding(f,n):
    c=Canvas();t=f/n
    # A decorated wedding arch, formally dressed couple, flowers and falling confetti.
    line(c,[(9,70),(9,20),(20,9),(60,9),(71,20),(71,70)],'T',5)
    for x,y in ((9,22),(19,10),(32,9),(48,9),(61,10),(71,22)):
        c.rect(x-4,y-4,9,9,'G');c.rect(x-2,y-2,5,5,'M')
    c.rect(19,24,16,16,'E');c.rect(19,24,16,5,'h');c.rect(17,40,20,29,'D');poly(c,[(23,40),(31,40),(27,53)],'W')
    poly(c,[(48,22),(61,22),(69,50),(41,50)],'W');c.rect(48,26,13,14,'S');poly(c,[(48,40),(61,40),(68,70),(41,70)],'W')
    c.rect(38,46,9,9,'M');c.rect(41,49,3,3,'Y');line(c,[(33,43),(40,50)],'E',4);line(c,[(49,43),(44,50)],'S',4)
    for i,x in enumerate((15,38,64)):
        y=15+int((t*21+i*7)%21);c.rect(x,y,3,4,('Y','P','C')[i])
    c.outline();return c

SOCIAL_PEOPLE={
 'friend':(frame_friend,'A friend shares an umbrella with another person in the rain.'),
 'boyfriend':(frame_boyfriend,'A romantic male partner offers a flower; the boyfriend is highlighted.'),
 'girlfriend':(frame_girlfriend,'A romantic female partner offers a gift; the girlfriend is highlighted.'),
 'husband':(frame_husband,'A married man is highlighted beside his spouse, with wedding bands visible.'),
 'wife':(frame_wife,'A married woman is highlighted beside her spouse and their wedding rings.'),
 'partner':(frame_partner,'Two partners bring equal halves of a heart together.'),
 'enemy':(frame_enemy,'Two hostile opponents face each other with a disagreement symbol, without violence.'),
 'wedding':(frame_wedding,'A formally dressed couple stands beneath a decorated wedding arch as confetti falls.'),
}
