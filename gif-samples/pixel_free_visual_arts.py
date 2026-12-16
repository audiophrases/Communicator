"""Individual visual arts and leisure illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_collection(f,n):
    c=Canvas();t=f/n
    # A collector adds the final mineral specimen to a display case.
    c.rect(6,9,68,64,'H');c.rect(10,13,60,56,'L');c.rect(10,38,60,3,'T');c.rect(29,13,3,56,'T');c.rect(49,13,3,56,'T')
    for i,(x,y,col) in enumerate(((20,26,'B'),(40,26,'P'),(60,26,'G'),(20,54,'R'),(40,54,'Y'))):
        poly(c,[(x-7,y+6),(x-6,y-3),(x,y-9),(x+6,y-3),(x+7,y+6)],col);line(c,[(x,y-8),(x-2,y+5)],'W',1);c.rect(x-7,y+8,15,2,'N')
    u=min(1,t*1.35);x=60;y=12+round(42*u);poly(c,[(x-6,y+5),(x-5,y-3),(x+1,y-8),(x+6,y-2),(x+7,y+5)],'C');line(c,[(x+1,y-7),(x-2,y+4)],'W',1);c.rect(53,62,15,2,'N');c.outline();return c


def frame_exhibition(f,n):
    c=Canvas();t=f/n
    # Visitors walk past multiple framed artworks in an exhibition gallery.
    c.rect(5,5,70,69,'L');c.rect(5,59,70,15,'N')
    for x,col in ((9,'B'),(32,'G'),(55,'P')):
        c.rect(x,12,17,26,'H');c.rect(x+2,14,13,22,'W');poly(c,[(x+3,33),(x+8,22),(x+13,29),(x+14,21),(x+14,33)],col);c.rect(x+5,41,7,2,'D')
    for i,(x,skin,col) in enumerate(((17+round(15*t),'S','R'),(48+round(9*t),'E','B'))):
        c.rect(x-4,43,9,9,skin);c.rect(x-4,43,9,3,'H');c.rect(x-6,52,13,11,col);p=round(2*sin(t*6*pi+i));line(c,[(x-3,63),(x-3+p,71)],'D',3);line(c,[(x+3,63),(x+3-p,71)],'D',3)
    c.outline();return c


def frame_leisure(f,n):
    c=Canvas();t=f/n
    # A relaxed person reads in a hammock beneath a tree during free time.
    c.rect(5,63,70,11,'G');c.rect(10,17,6,48,'H');c.rect(65,13,6,52,'H');poly(c,[(5,19),(9,7),(23,5),(32,13),(27,25),(5,26)],'G');poly(c,[(53,15),(60,5),(73,5),(75,23),(59,25)],'g');d=round(4*sin(t*2*pi));line(c,[(13,33),(26,48+d),(40,53+d),(54,48+d),(68,33)],'B',5);poly(c,[(26,43+d),(35,38+d),(50,43+d),(58,45+d),(53,49+d),(34,48+d)],'P');c.rect(20,33+d,12,12,'S');c.rect(20,33+d,12,4,'A');poly(c,[(33,31+d),(42,34+d),(49,29+d),(49,40+d),(42,44+d),(33,40+d)],'W');line(c,[(42,34+d),(42,44+d)],'N',1);c.outline();return c


def frame_photography(f,n):
    c=Canvas();t=f/n
    # A camera frames a landscape and captures it with a brief shutter flash.
    c.rect(5,5,70,69,'C');poly(c,[(5,42),(22,18),(43,42)],'B');poly(c,[(30,42),(53,12),(75,42)],'N');poly(c,[(45,23),(53,12),(61,23),(54,21),(50,26)],'W');c.rect(5,42,70,32,'G');c.rect(12,37,56,35,'D');c.rect(19,31,19,7,'N');c.rect(17,42,12,5,'C');c.rect(55,40,9,6,'Y')
    for r,col in ((17,'N'),(14,'K'),(10,'B'),(6,'C')):poly(c,[(40+round(r*cos(a*pi/24)),54+round(r*sin(a*pi/24))) for a in range(48)],col)
    c.rect(36,48,4,4,'W');
    if .45<t<.65:
        poly(c,[(58,11),(54,20),(46,23),(54,27),(58,36),(62,27),(70,23),(62,19)],'W')
    c.outline();return c


def frame_portrait(f,n):
    c=Canvas();t=f/n
    # A portrait painting contains an identifiable head-and-shoulders composition.
    c.rect(10,6,60,68,'H');c.rect(13,9,54,62,'Y');c.rect(17,13,46,54,'C');poly(c,[(25,27),(30,19),(47,19),(54,27),(54,44),(47,51),(33,51),(25,43)],'E');poly(c,[(24,29),(24,21),(32,16),(47,16),(55,23),(55,32),(48,26),(35,24),(29,30)],'h');c.rect(31,32,4,3,'D');c.rect(45,32,4,3,'D');line(c,[(36,43),(40,45),(44,43)],'H',2);poly(c,[(33,49),(47,49),(58,59),(58,66),(22,66),(22,59)],'P');d=round(4*sin(t*2*pi));line(c,[(64,44+d),(73,32+d)],'T',4);line(c,[(61,48+d),(65,42+d)],'P',4);c.outline();return c


def frame_poster(f,n):
    c=Canvas();t=f/n
    # A large illustrated announcement is attached to a public noticeboard.
    c.rect(6,6,68,68,'T');c.rect(10,10,60,60,'H');c.rect(17,13,46,55,'W');c.rect(21,17,38,7,'R');c.rect(22,28,36,23,'B');poly(c,[(28,46),(32,34),(40,40),(48,31),(53,46)],'Y');c.rect(22,55,34,3,'D');c.rect(22,61,24,2,'N');c.rect(18,14,4,4,'R');d=round(8*(1-min(1,t*1.4)));c.rect(58,14-d,4,4,'R');c.rect(18,64,4,4,'G');c.rect(58,64,4,4,'G');c.outline();return c

FREE_VISUAL_ARTS={
 'collection':(frame_collection,'A collector adds a mineral specimen to a display of other specimens.'),
 'exhibition':(frame_exhibition,'Visitors move through a gallery displaying multiple artworks.'),
 'leisure':(frame_leisure,'A person relaxes in a hammock and reads during free time.'),
 'photography':(frame_photography,'A camera captures a mountain landscape with a shutter flash.'),
 'portrait':(frame_portrait,'A framed head-and-shoulders painting is finished with a paintbrush.'),
 'poster':(frame_poster,'An illustrated announcement is pinned to a public noticeboard.'),
}
