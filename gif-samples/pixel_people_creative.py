"""Individually authored educational and creative occupations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_teacher(f,n):
    c=Canvas();t=f/n
    # A teacher explains a geometric problem at a classroom board.
    c.rect(35,7,40,47,'T');c.rect(38,10,34,41,'g')
    line(c,[(43,39),(56,18),(67,39),(43,39)],'W',2);c.rect(54,34,5,5,'W')
    c.rect(10,12,23,24,'E');c.rect(10,12,23,6,'h');c.rect(14,24,4,4,'K');c.rect(27,24,4,4,'K');line(c,[(16,32),(22,34),(28,32)],'K',1)
    c.rect(8,36,28,25,'B');line(c,[(15,61),(14,73)],'D',7);line(c,[(28,61),(29,73)],'D',7)
    d=round(4*sin(t*2*pi));line(c,[(33,40),(43,37),(50,27+d)],'E',5);line(c,[(48,29+d),(58,17+d)],'T',2)
    c.rect(37,54,38,5,'H');c.outline();return c


def frame_student(f,n):
    c=Canvas();t=f/n
    # A student sits at a desk studying an open textbook and taking notes.
    poly(c,[(18,6),(40,6),(49,14),(49,29),(40,37),(18,37),(10,29),(10,14)],'S');c.rect(14,6,31,7,'H')
    c.rect(21,21,4,4,'K');c.rect(36,21,4,4,'K');line(c,[(23,30),(36,30)],'K',1);c.rect(10,37,39,20,'G')
    c.rect(4,58,72,8,'T');c.rect(9,66,5,9,'H');c.rect(66,66,5,9,'H')
    poly(c,[(9,46),(26,49),(40,45),(40,59),(26,62),(9,59)],'W');line(c,[(26,49),(26,62)],'N',2)
    c.rect(45,47,24,13,'W');c.rect(48,50,14,2,'N');c.rect(48,54,10,2,'N')
    d=round(4*sin(t*2*pi));line(c,[(44,42),(54,48),(54+d,55)],'S',5);line(c,[(54+d,55),(61+d,43)],'Y',2)
    c.outline();return c


def frame_artist(f,n):
    c=Canvas();t=f/n
    # A visual artist paints a landscape on a canvas mounted on an easel.
    c.rect(39,9,34,42,'T');c.rect(42,12,28,36,'W');c.rect(44,14,24,20,'C')
    poly(c,[(44,35),(53,24),(68,36),(68,46),(44,46)],'G');c.rect(59,17,6,6,'Y')
    line(c,[(45,51),(40,74)],'H',4);line(c,[(66,51),(71,74)],'H',4)
    c.rect(8,11,22,23,'E');c.rect(8,11,22,7,'h');c.rect(23,22,4,4,'K');c.rect(6,34,26,38,'P')
    poly(c,[(8,45),(22,45),(28,51),(23,60),(8,60),(3,53)],'T')
    for x,y,col in ((9,49,'R'),(17,48,'B'),(21,54,'Y')):c.rect(x,y,5,5,col)
    d=round(4*sin(t*2*pi));line(c,[(28,40),(37,44),(45,32+d)],'E',5);line(c,[(43,35+d),(55,23+d)],'H',3);c.rect(54,22+d,4,4,'G')
    c.outline();return c


def frame_actor(f,n):
    c=Canvas();t=f/n
    # A stage actor delivers a dramatic line beneath theatrical curtains.
    c.rect(4,5,72,8,'r');poly(c,[(4,9),(20,9),(18,31),(10,43),(16,71),(4,71)],'R');poly(c,[(76,9),(60,9),(62,31),(70,43),(64,71),(76,71)],'R')
    c.rect(5,71,70,5,'T');poly(c,[(30,18),(48,18),(55,26),(55,40),(48,47),(30,47),(23,40),(23,26)],'S');c.rect(27,18,24,6,'A')
    c.rect(30,31,4,4,'K');c.rect(45,31,4,4,'K');c.rect(34,40,11,5,'K');c.rect(36,40,7,2,'W')
    poly(c,[(29,47),(49,47),(58,67),(21,67)],'P');poly(c,[(35,47),(39,58),(43,47)],'W')
    d=round(5*sin(t*2*pi));line(c,[(28,51),(19,39),(17,28+d)],'S',5);line(c,[(49,51),(59,42),(60,32-d)],'S',5)
    c.outline();return c


def frame_singer(f,n):
    c=Canvas();t=f/n
    # A vocalist sings into a microphone, with rhythmic musical notes.
    poly(c,[(16,9),(39,9),(47,17),(47,34),(39,43),(16,43),(8,34),(8,17)],'E');c.rect(12,9,31,7,'h')
    c.rect(19,24,4,4,'K');c.rect(34,24,4,4,'K');d=round(2*sin(t*4*pi));c.rect(23,34-d,13,7+2*d,'K');c.rect(25,34-d,9,2,'W')
    c.rect(10,43,35,30,'B');line(c,[(40,48),(49,53),(51,41)],'E',6);line(c,[(51,41),(57,30)],'D',5);c.rect(53,25,11,11,'N')
    for i,x in enumerate((55,67)):
        y=6+round(3*sin(t*2*pi+i));c.rect(x,y,3,14,'P');c.rect(x-5,y+11,8,5,'P');c.rect(x,y,8,3,'P')
    c.outline();return c


def frame_writer(f,n):
    c=Canvas();t=f/n
    # A writer works at a desk, adding successive lines to a manuscript.
    c.rect(8,8,24,25,'S');c.rect(8,8,24,6,'H');c.rect(12,20,4,4,'K');c.rect(25,20,4,4,'K');c.rect(6,33,28,27,'C')
    c.rect(4,61,72,8,'T');c.rect(9,69,5,6,'H');c.rect(66,69,5,6,'H')
    poly(c,[(32,19),(68,19),(74,62),(30,62)],'W')
    for i in range(7):
        if i<=int(t*8):c.rect(37,25+i*5,25-i%3*3,2,'D')
    y=28+round(29*t);x=40+round(18*(t*7%1));line(c,[(29,40),(34,48),(x,y)],'S',6);line(c,[(x,y),(x+8,y-9)],'B',3)
    c.outline();return c


def frame_interpreter(f,n):
    c=Canvas();t=f/n
    # An interpreter mediates between speakers using different languages.
    for x,col,skin,hair in ((15,'B','S','H'),(40,'G','E','h'),(65,'P','S','A')):
        c.rect(x-8,35,17,17,skin);c.rect(x-8,35,17,5,hair);c.rect(x-4,44,3,3,'K');c.rect(x+3,44,3,3,'K');c.rect(x-10,52,21,22,col)
    poly(c,[(4,7),(27,7),(27,23),(17,23),(12,30),(12,23),(4,23)],'W');c.rect(8,12,15,3,'B');c.rect(8,17,10,2,'B')
    poly(c,[(53,7),(76,7),(76,23),(68,23),(63,30),(63,23),(53,23)],'W');line(c,[(58,11),(70,19)],'P',2);line(c,[(70,11),(58,19)],'P',2)
    if t<.5:line(c,[(22,32),(35,32)],'O',3);poly(c,[(31,28),(39,32),(31,36)],'O')
    else:line(c,[(45,32),(58,32)],'O',3);poly(c,[(54,28),(62,32),(54,36)],'O')
    c.outline();return c


def frame_waiter(f,n):
    c=Canvas();t=f/n
    # A restaurant waiter carries a serving tray with a cup and covered dish.
    poly(c,[(14,9),(33,9),(41,17),(41,31),(33,39),(14,39),(6,31),(6,17)],'E');c.rect(10,9,27,6,'h');c.rect(16,23,4,4,'K');c.rect(29,23,4,4,'K');line(c,[(16,32),(23,35),(30,32)],'K',2)
    c.rect(8,39,32,33,'W');poly(c,[(10,39),(23,48),(37,39),(37,72),(10,72)],'D');poly(c,[(17,40),(23,44),(29,40),(29,49),(23,46),(17,49)],'R')
    d=round(2*sin(t*2*pi));line(c,[(35,43),(48,54),(56,43+d)],'E',6);c.rect(41,39+d,35,5,'N')
    poly(c,[(44,37+d),(46,28+d),(53,24+d),(60,28+d),(62,37+d)],'N');c.rect(51,21+d,4,4,'D');c.rect(65,28+d,8,11,'W');line(c,[(73,30+d),(77,30+d),(77,36+d),(73,36+d)],'W',2)
    c.outline();return c

CREATIVE_PEOPLE={
 'teacher':(frame_teacher,'A teacher explains a geometric problem at a classroom board.'),
 'student':(frame_student,'A student studies an open textbook and takes notes at a desk.'),
 'artist':(frame_artist,'A visual artist paints a landscape on an easel-mounted canvas.'),
 'actor':(frame_actor,'A stage actor performs beneath theatrical curtains.'),
 'singer':(frame_singer,'A vocalist sings into a microphone with rhythmic musical notes.'),
 'writer':(frame_writer,'A writer adds successive lines to a manuscript at a desk.'),
 'interpreter':(frame_interpreter,'An interpreter mediates communication between speakers using different languages.'),
 'waiter':(frame_waiter,'A restaurant waiter carries a tray with a cup and covered dish.'),
}
