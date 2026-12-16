"""Individual remaining lexical action concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_admit(f,n):
    c=Canvas();t=f/n
    # A person acknowledges responsibility for an accidentally broken vase.
    c.rect(8,16,30,29,'S');c.rect(8,16,30,7,'H');c.rect(14,28,5,4,'K');c.rect(27,28,5,4,'K');line(c,[(15,39),(23,36),(31,39)],'K',2);c.rect(5,45,36,29,'B');d=round(4*sin(t*pi));line(c,[(35,60),(30,51),(23,49+d)],'S',6);c.rect(46,66,29,8,'T');poly(c,[(49,65),(55,53),(59,59),(66,53),(71,65)],'C');poly(c,[(51,50),(56,42),(62,48),(57,55)],'C');poly(c,[(65,49),(72,45),(74,55),(69,58)],'C');poly(c,[(42,5),(72,5),(76,11),(76,24),(68,30),(47,30),(35,38),(42,25)],'W');line(c,[(49,16),(55,22),(68,10)],'G',3);c.outline();return c


def frame_claim(f,n):
    c=Canvas();t=f/n
    # One speaker makes a definite assertion about an object not yet examined.
    c.rect(8,40,25,24,'E');c.rect(8,40,25,6,'h');c.rect(14,50,4,3,'K');c.rect(25,50,4,3,'K');c.rect(5,64,31,11,'P');c.rect(50,40,23,24,'S');c.rect(50,40,23,6,'A');c.rect(54,50,4,3,'K');c.rect(65,50,4,3,'K');c.rect(47,64,29,11,'G');poly(c,[(6,6),(44,6),(49,12),(49,28),(42,34),(25,34),(17,42),(17,34),(6,28)],'W');poly(c,[(13,16),(22,10),(33,16),(30,24),(23,30),(16,24)],'Y');c.rect(36,12,4,10,'R');c.rect(36,25,4,4,'R');d=round(3*sin(t*2*pi));line(c,[(32,67),(40,53),(45,45+d)],'E',5);c.outline();return c


def frame_determine(f,n):
    c=Canvas();t=f/n
    # Measurement establishes an exact result rather than relying on a guess.
    c.rect(7,14,66,42,'L');c.rect(14,29,48,18,'B');c.rect(15,30,46,4,'C');c.rect(10,51,60,8,'D');c.rect(10,60,60,7,'N');
    for i in range(12):c.rect(12+i*5,51,1,6 if i%2==0 else 3,'W')
    d=round(9*(1-min(1,t*1.5)));c.rect(61+d,20,3,39,'O');c.rect(55+d,19,9,5,'O');c.rect(55+d,43,9,5,'O');
    if t>.6:line(c,[(27,8),(33,13),(43,5)],'G',3)
    c.outline();return c


def frame_exist(f,n):
    c=Canvas();t=f/n
    # A scientist verifies that a tiny living organism is present under a microscope.
    c.rect(7,64,33,10,'D');c.rect(16,54,10,10,'N');line(c,[(18,55),(11,43),(12,26),(24,15),(34,22)],'B',7);line(c,[(33,12),(24,27)],'D',8);c.rect(20,41,20,5,'N');c.rect(26,38,10,3,'C');x=57;y=32;r=17;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'C');d=round(3*sin(t*2*pi));poly(c,[(47+d,29),(51+d,23),(59+d,24),(65+d,32),(60+d,39),(51+d,37)],'G');c.rect(53+d,29,4,4,'g');line(c,[(63+d,31),(70+d,27)],'g',2);line(c,[(49,58),(55,64),(69,51)],'G',3);c.outline();return c


def frame_fancy(f,n):
    c=Canvas();t=f/n
    # A person feels like having a particular dessert.
    c.rect(8,37,29,30,'S');c.rect(8,37,29,7,'A');c.rect(15,49,4,3,'K');c.rect(27,49,4,3,'K');line(c,[(15,60),(23,64),(31,60)],'K',2);c.rect(5,67,35,8,'G');c.rect(34,30,6,6,'N');c.rect(40,23,7,6,'N');poly(c,[(43,8),(51,5),(68,5),(75,12),(75,33),(68,39),(50,39),(43,32)],'W');d=round(2*sin(t*2*pi));poly(c,[(51,22+d),(67,22+d),(59,36+d)],'T');poly(c,[(50,21+d),(52,13+d),(59,10+d),(66,13+d),(69,21+d),(65,25+d),(54,25+d)],'M');c.rect(56,13+d,4,4,'L');c.outline();return c


def frame_seem(f,n):
    c=Canvas();t=f/n
    # A distant silhouette appears to be a person but is actually a coat on a stand.
    c.rect(5,7,70,67,'N');c.rect(9,11,62,59,'L');
    if t<.45:
        c.rect(30,17,18,16,'D');poly(c,[(29,33),(49,33),(58,45),(53,61),(27,61),(21,45)],'D');c.rect(33,59,5,10,'D');c.rect(43,59,5,10,'D')
    else:
        c.rect(38,13,4,52,'H');line(c,[(25,68),(40,62),(55,68)],'H',3);poly(c,[(29,26),(50,26),(59,38),(53,60),(27,60),(21,38)],'B');poly(c,[(34,26),(40,35),(46,26)],'W');c.rect(28,16,24,7,'T');c.rect(33,8,14,9,'T')
    d=round(2*sin(t*2*pi));line(c,[(12,17+d),(17,12+d),(23,17+d),(19,23+d)],'P',2);c.rect(17,26+d,3,3,'P');c.outline();return c


def frame_tend(f,n):
    c=Canvas();t=f/n
    # Repeated observations reveal a tendency rather than an absolute rule.
    c.rect(5,6,70,68,'W');line(c,[(12,12),(12,62),(69,62)],'D',2);pts=[(18,54),(26,45),(34,50),(42,33),(50,39),(58,23),(66,18)]
    for i,(x,y) in enumerate(pts):
        if t>=i*.09:c.rect(x-2,y-2,5,5,'B')
    if t>.3:
        u=min(1,(t-.3)*2);line(c,[(17,55),(17+round(50*u),55-round(39*u))],'O',2)
    c.outline();return c


def frame_wish(f,n):
    c=Canvas();t=f/n
    # A person makes a wish before blowing out a birthday candle.
    c.rect(25,7,30,29,'E');c.rect(25,7,30,7,'h');line(c,[(30,21),(37,21)],'K',2);line(c,[(43,21),(50,21)],'K',2);line(c,[(35,29),(40,31),(45,29)],'K',1);c.rect(20,36,40,16,'P');c.rect(8,65,64,9,'T');c.rect(19,53,42,14,'Y');c.rect(19,51,42,6,'M');c.rect(37,39,6,13,'B');d=round(2*sin(t*4*pi));
    if t<.75:poly(c,[(36,38),(40+d,28),(44,38),(40,42)],'O');c.rect(39,35,3,5,'Y')
    else:line(c,[(40,38),(44+d,31),(40+d,25)],'N',2)
    c.outline();return c

ACTIONS_ABSTRACT_FINAL={
 'admit':(frame_admit,'A person acknowledges responsibility for an accidentally broken vase.'),
 'claim':(frame_claim,'A speaker makes a definite assertion about an object not yet examined.'),
 'determine':(frame_determine,'Measurement establishes an exact result using a ruler and measuring guide.'),
 'exist':(frame_exist,'An organism is observed under a microscope, demonstrating its presence.'),
 'fancy':(frame_fancy,'A person feels like having an ice cream, using the desire sense.'),
 'seem':(frame_seem,'A silhouette seems to be a person before being revealed as a coat stand.'),
 'tend':(frame_tend,'Repeated observations show a general trend with individual exceptions.'),
 'wish':(frame_wish,'A person closes their eyes to make a wish before blowing out a birthday candle.'),
}
