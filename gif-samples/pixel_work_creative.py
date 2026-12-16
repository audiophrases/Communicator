"""Individually authored creative professions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_actress(f,n):
    c=Canvas();t=f/n
    c.rect(6,5,68,69,'D');c.rect(6,5,9,58,'R');c.rect(65,5,9,58,'R');poly(c,[(31,5),(49,5),(64,65),(16,65)],'T');c.rect(6,65,68,9,'H');poly(c,[(29,18),(33,11),(45,11),(51,18),(53,33),(46,36),(30,36),(27,28)],'A');c.rect(32,18,16,16,'S');c.rect(35,24,3,2,'D');c.rect(43,24,3,2,'D');c.rect(37,30,7,2,'r');c.rect(35,34,11,15,'P');poly(c,[(35,47),(46,47),(55,64),(25,64)],'M');d=round(4*sin(t*2*pi));line(c,[(35,36),(24,30),(19,20+d)],'S',4);line(c,[(46,36),(55,31),(61,20-d)],'S',4);c.outline();return c


def frame_author(f,n):
    c=Canvas();t=f/n
    # An author writes a manuscript beside a completed bound book.
    c.rect(5,48,70,25,'T');c.rect(14,12,16,16,'E');c.rect(14,12,16,5,'h');c.rect(11,28,22,22,'G');c.rect(21,51,31,20,'W');c.rect(24,54,24,2,'N');c.rect(24,59,24,2,'N');c.rect(24,64,round(23*t),2,'D');d=round(15*t);line(c,[(31,32),(39,45),(25+d,57)],'E',4);line(c,[(25+d,64),(31+d,48)],'B',2);c.rect(55,30,17,34,'P');c.rect(55,30,4,34,'p');c.rect(61,35,8,4,'Y');c.rect(61,42,8,2,'L');c.rect(56,62,15,2,'W');c.outline();return c


def frame_editor(f,n):
    c=Canvas();t=f/n
    # An editor reviews a manuscript and marks a correction with a red pencil.
    c.rect(6,7,68,66,'L');c.rect(14,9,14,15,'S');c.rect(14,9,14,5,'H');c.rect(13,16,7,4,'D');c.rect(22,16,7,4,'D');c.rect(12,24,19,21,'B');c.rect(6,45,68,27,'T');c.rect(29,31,41,38,'W');
    for i in range(5):c.rect(33,36+i*6,32-i%2*8,2,'N')
    d=round(17*t);line(c,[(29,28),(36,39),(40+d,44)],'S',4);line(c,[(38+d,48),(45+d,34)],'R',3)
    if t>.35:line(c,[(35,44),(51,44)],'R',2)
    if t>.65:line(c,[(36,57),(40,53),(44,57)],'R',2)
    c.outline();return c


def frame_designer(f,n):
    c=Canvas();t=f/n
    # A designer develops a clothing concept using a sketch and fabric samples.
    c.rect(5,7,70,66,'L');c.rect(10,9,14,15,'E');c.rect(10,9,14,5,'H');c.rect(7,24,20,20,'P');c.rect(5,44,70,29,'T');c.rect(31,11,39,42,'W');poly(c,[(38,25),(45,20),(51,24),(57,20),(64,25),(59,34),(56,31),(56,47),(45,47),(45,31),(42,34)],'B');c.rect(39,56,10,12,'G');c.rect(51,56,10,12,'R');c.rect(63,56,9,12,'P');d=round(6*sin(t*2*pi));line(c,[(24,27),(31,31),(41,26+d)],'E',4);line(c,[(40,31+d),(49,19+d)],'D',2);c.outline();return c


def frame_design(f,n):
    c=Canvas();t=f/n
    # A chair design progresses from a dimensioned sketch to a physical prototype.
    c.rect(6,7,35,65,'W');c.rect(10,12,27,3,'B');
    for y in range(20,68,6):c.rect(9,y,29,1,'N')
    line(c,[(16,23),(16,46),(32,46),(32,64)],'B',2);line(c,[(16,23),(28,23),(28,39),(35,39),(35,59)],'B',2);line(c,[(16,46),(16,64)],'B',2);line(c,[(12,23),(12,64)],'O',1);c.rect(10,23,5,1,'O');c.rect(10,64,5,1,'O');u=min(1,t*1.35);d=round(8*(1-u));c.rect(49,20+d,18,25,'T');c.rect(49,45+d,23,6,'H');c.rect(51,51+d,4,14,'T');c.rect(66,51+d,4,14,'T');poly(c,[(36,32),(44,32),(44,28),(49,36),(44,44),(44,40),(36,40)],'O');c.outline();return c


def frame_painter(f,n):
    c=Canvas();t=f/n
    # A painter applies colour to a landscape on an easel.
    c.rect(9,10,15,15,'S');c.rect(7,8,19,5,'B');c.rect(7,25,21,24,'G');c.rect(10,49,7,23,'D');c.rect(21,49,7,23,'D');line(c,[(41,35),(35,73)],'H',4);line(c,[(64,35),(72,73)],'H',4);c.rect(34,9,38,44,'W');c.rect(38,13,30,36,'C');poly(c,[(38,39),(47,25),(55,35),(63,21),(68,36),(68,49),(38,49)],'B');k=round(25*t);c.rect(39,43,k,5,'G');d=round(8*sin(t*2*pi));line(c,[(26,28),(34,39),(43+d,40)],'S',4);line(c,[(40+d,42),(54+d,34)],'T',3);c.rect(53+d,32,5,4,'G');poly(c,[(5,40),(15,36),(20,41),(17,49),(6,48)],'T');c.rect(7,40,4,3,'R');c.rect(12,43,4,3,'Y');c.outline();return c


def frame_photographer(f,n):
    c=Canvas();t=f/n
    # A photographer looks through a camera viewfinder and takes a photograph.
    c.rect(12,12,24,24,'E');c.rect(11,10,26,8,'h');c.rect(15,35,20,8,'E');poly(c,[(11,43),(35,43),(47,58),(43,72),(6,72),(5,57)],'B');c.rect(35,25,31,20,'D');c.rect(39,21,11,5,'N');c.rect(64,28,9,14,'N');c.rect(71,30,4,10,'K');c.rect(40,29,9,5,'C');line(c,[(33,48),(43,49),(48,42)],'E',6);line(c,[(12,47),(17,34),(35,32)],'E',5)
    if .4<t<.6:poly(c,[(66,5),(68,12),(75,15),(68,18),(66,25),(64,18),(57,15),(64,12)],'Y')
    else:c.rect(54,22,7,3,'N')
    c.outline();return c


def frame_model(f,n):
    c=Canvas();t=f/n
    # A fashion model poses on a runway in front of camera flashes.
    c.rect(5,5,70,69,'D');poly(c,[(30,25),(50,25),(65,74),(15,74)],'N');c.rect(34,8,12,14,'E');c.rect(33,6,14,6,'h');c.rect(34,22,12,17,'P');poly(c,[(34,38),(46,38),(55,51),(25,51)],'M');d=round(4*sin(t*2*pi));line(c,[(37,51),(35+d,61),(38+d,70)],'E',4);line(c,[(43,51),(46-d,61),(43-d,70)],'E',4);c.rect(34+d,70,8,4,'P');c.rect(40-d,70,8,4,'P');line(c,[(34,25),(27,34),(32,39)],'E',3);line(c,[(46,25),(52,35),(51,44)],'E',3)
    for i,x in enumerate((10,63)):
        c.rect(x,49,8,6,'K');c.rect(x+2,46,4,3,'N')
        if (int(t*4)+i)%3==0:c.rect(x+3,39,2,6,'W');c.rect(x,41,8,2,'W')
    c.outline();return c

WORK_CREATIVE={
 'actress':(frame_actress,'An actress performs a theatrical gesture on a curtained stage.'),
 'author':(frame_author,'An author writes a manuscript beside a completed book.'),
 'editor':(frame_editor,'An editor reads and marks corrections on a manuscript.'),
 'designer':(frame_designer,'A clothing designer develops a sketch and chooses fabric samples.'),
 'design':(frame_design,'A dimensioned chair sketch develops into a physical prototype.'),
 'painter':(frame_painter,'A painter applies colour to a landscape painting on an easel.'),
 'photographer':(frame_photographer,'A photographer holds a camera to their eye and takes a photograph.'),
 'model':(frame_model,'A fashion model poses on a runway in front of cameras.'),
}
