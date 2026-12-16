"""Final cross-listed food-page concepts. Individually authored; visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_communication_board(f,n):
    c=Canvas();t=f/n
    # A communication board contains a grid of recognizable pictorial choices.
    c.rect(5,5,70,62,'D');c.rect(8,8,64,56,'W')
    for row in range(2):
        for col in range(3):c.rect(11+col*20,11+row*25,18,23,'L')
    # Drink, food, home.
    c.rect(15,16,9,13,'B');c.rect(17,17,5,10,'C');line(c,[(24,19),(27,19),(27,25),(24,25)],'B',2)
    poly(c,[(40,17),(34,14),(30,19),(31,26),(40,30),(48,26),(49,19),(45,14)],'R');c.rect(39,11,3,7,'H');c.rect(42,12,5,3,'G')
    c.rect(53,21,15,12,'T');poly(c,[(51,21),(60,13),(70,21)],'R');c.rect(59,25,5,8,'H')
    # Person, heart, yes.
    c.rect(16,39,9,9,'S');c.rect(16,39,9,3,'H');c.rect(14,48,13,9,'G')
    poly(c,[(40,42),(35,38),(31,41),(32,47),(40,55),(48,47),(49,41),(45,38)],'M')
    line(c,[(54,47),(59,52),(68,41)],'G',4)
    # A finger selects the drink pictogram, while the other choices remain visible.
    d=round(4*sin(t*pi));poly(c,[(30,75),(19,56),(17,38-d),(19,28-d),(23,28-d),(26,48),(31,43),(37,46),(46,62),(46,75)],'S');line(c,[(13,13),(28,13),(28,32),(13,32),(13,13)],'O',2)
    c.outline();return c


def frame_married(f,n):
    c=Canvas();t=f/n
    # A married couple stands together with intertwined wedding bands above them.
    for x,skin,hair,col in ((22,'E','h','B'),(58,'S','A','P')):
        poly(c,[(x-11,28),(x-6,21),(x+6,21),(x+11,28),(x+11,43),(x+5,49),(x-5,49),(x-11,43)],skin);c.rect(x-10,23,20,6,hair);c.rect(x-6,34,4,4,'K');c.rect(x+3,34,4,4,'K');line(c,[(x-4,43),(x,45),(x+4,43)],'K',1);c.rect(x-12,49,24,17,col);c.rect(x-8,66,6,9,'D');c.rect(x+2,66,6,9,'D')
    line(c,[(33,54),(40,60)],'E',5);line(c,[(47,54),(40,60)],'S',5)
    for x,y in ((34,12),(46,12)):
        line(c,[(x+round(10*cos(i*pi/16)),y+round(8*sin(i*pi/16))) for i in range(33)],'y',4);line(c,[(x+round(9*cos(i*pi/16)),y+round(7*sin(i*pi/16))) for i in range(33)],'Y',2)
    d=round(2*sin(t*2*pi));c.rect(52,5+d,3,3,'W');c.outline();return c


def frame_online(f,n):
    c=Canvas();t=f/n
    # A computer and a mobile device exchange packets through an internet connection.
    c.rect(5,25,43,33,'D');c.rect(8,28,37,25,'B');c.rect(19,58,14,6,'N');c.rect(12,64,28,4,'D');c.rect(14,34,24,15,'C');line(c,[(19,39),(33,39)],'W',2);line(c,[(19,44),(29,44)],'W',2)
    c.rect(56,34,18,36,'D');c.rect(59,38,12,25,'C');c.rect(63,65,4,2,'N')
    x,y=48,9
    for r in (5,10,15):line(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(2,23)],'G',2)
    pts=[(43,37),(50,37),(50,48),(56,48)];line(c,pts,'N',2);i=min(2,int(t*3));q=t*3-i;xx=round(pts[i][0]+q*(pts[i+1][0]-pts[i][0]));yy=round(pts[i][1]+q*(pts[i+1][1]-pts[i][1]));c.rect(xx-2,yy-2,5,5,'Y');c.outline();return c


def frame_together(f,n):
    c=Canvas();t=f/n
    # Three people cooperate to carry one shared object.
    c.rect(5,73,70,3,'N');d=round(2*sin(t*2*pi))
    for x,skin,hair,col in ((14,'S','H','G'),(40,'E','h','B'),(66,'S','A','P')):
        c.rect(x-8,12+d,16,17,skin);c.rect(x-8,12+d,16,5,hair);c.rect(x-4,20+d,3,3,'K');c.rect(x+2,20+d,3,3,'K');line(c,[(x-4,26+d),(x,28+d),(x+4,26+d)],'K',1);c.rect(x-10,29+d,20,22,col);c.rect(x-7,57,5,16,'D');c.rect(x+2,57,5,16,'D')
    c.rect(6,43+d,68,17,'T');c.rect(6,43+d,68,4,'L');c.rect(6,57+d,68,3,'H')
    for x,skin in ((14,'S'),(40,'E'),(66,'S')):line(c,[(x-8,35+d),(x-11,44+d),(x-4,47+d)],skin,4);line(c,[(x+8,35+d),(x+11,44+d),(x+4,47+d)],skin,4)
    c.outline();return c


def frame_fine(f,n):
    c=Canvas();t=f/n
    # Fine in the everyday response 'I'm fine': an at-ease person gives an OK hand gesture.
    poly(c,[(13,17),(24,8),(41,8),(51,17),(54,35),(48,49),(39,55),(25,55),(15,47),(10,35)],'S');poly(c,[(13,17),(24,8),(41,8),(51,17),(53,26),(38,20),(26,23),(11,27)],'H');c.rect(20,31,5,5,'K');c.rect(39,31,5,5,'K');line(c,[(23,44),(32,48),(41,44)],'K',2);poly(c,[(25,55),(39,55),(51,63),(55,75),(9,75),(13,63)],'B')
    d=round(2*sin(t*2*pi));line(c,[(49,65),(65,57+d),(64,44+d)],'S',7);poly(c,[(56,32+d),(61,28+d),(68,28+d),(73,33+d),(73,42+d),(67,49+d),(59,46+d),(55,40+d)],'S');c.rect(61,34+d,6,7,'W');line(c,[(68,29+d),(69,16+d)],'S',4);line(c,[(73,32+d),(76,20+d)],'S',4);line(c,[(62,29+d),(60,19+d)],'S',4);c.outline();return c


def frame_well(f,n):
    c=Canvas();t=f/n
    # Well as an adverb: a person performs a practical task successfully and neatly.
    c.rect(6,56,68,8,'T');c.rect(12,64,5,10,'H');c.rect(63,64,5,10,'H');c.rect(9,12,23,23,'E');c.rect(9,12,23,6,'h');c.rect(13,23,4,4,'K');c.rect(25,23,4,4,'K');line(c,[(15,30),(20,32),(25,30)],'K',1);c.rect(7,35,27,21,'G')
    c.rect(38,32,31,24,'W');c.rect(43,36,21,3,'B');c.rect(43,42,21,2,'N');c.rect(43,47,21,2,'N');d=round(3*sin(t*pi));line(c,[(32,40),(39,46),(48+d,49)],'E',5);line(c,[(47+d,46),(54+d,50)],'Y',3)
    line(c,[(49,16),(55,22),(69,8)],'G',4);c.outline();return c

FOOD_FINAL={
 'communication board':(frame_communication_board,'A finger selects a recognizable drink pictogram from a six-cell communication board.'),
 'married':(frame_married,'A couple holds hands beneath intertwined wedding bands.'),
 'online':(frame_online,'A computer and mobile device exchange information through an active network connection.'),
 'together':(frame_together,'Three people cooperate to carry the same shared object.'),
 'fine':(frame_fine,'An at-ease smiling person makes an OK hand gesture in the sense of feeling fine.'),
 'well':(frame_well,'A person completes a practical task neatly and successfully, representing the adverb well.'),
}
