"""Individual scenes for ability, attention, skill and personal qualities."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_able(f,n):
    c=Canvas();t=f/n
    # A person succeeds in reaching an object on a high shelf using a stool.
    c.rect(43,15,32,5,'T');c.rect(68,20,5,55,'t')
    c.rect(53,5,13,10,'R');c.rect(54,5,4,10,'M')
    c.rect(12,61,29,6,'T');c.rect(15,67,5,9,'t');c.rect(33,67,5,9,'t')
    draw_person(c,26,13,shirt='G',shirt_sh='g',hair='H',skin='S',skin_sh='s',girl=False)
    d=round(13*min(1,t*3));line(c,[(38,37),(43,28),(51,25-d)],'S',5)
    if t>.5:line(c,[(53,38),(59,44),(72,29)],'G',4)
    c.outline();return c


def frame_active(f,n):
    c=Canvas();t=f/n;d=round(7*sin(t*4*pi))
    # Energetic movement: skipping rope, with changing feet and rope position.
    poly(c,[(31,10),(47,10),(53,17),(53,27),(46,33),(32,33),(26,27),(26,17)],'E')
    c.rect(28,10,23,7,'h');c.rect(33,22,4,3,'K');c.rect(45,22,4,3,'K');line(c,[(34,28),(40,30),(46,28)],'K',2)
    c.rect(29,33,22,20,'O');c.rect(43,35,7,17,'o')
    line(c,[(30,37),(17,43),(10,36)],'E',5);line(c,[(50,37),(63,43),(70,36)],'E',5)
    line(c,[(35,53),(30,61),(27,71-d)],'D',7);line(c,[(45,53),(50,61),(53,71+d)],'D',7)
    y=38+round(31*cos(t*2*pi));line(c,[(10,36),(5,(36+y)//2),(16,y),(40,y),(64,y),(75,(36+y)//2),(70,36)],'P',2)
    c.outline();return c


def frame_advanced(f,n):
    c=Canvas();t=f/n
    # A complex robotic mechanism performs a precise assembly task.
    c.rect(7,65,66,8,'D');c.rect(12,58,22,7,'n');c.rect(18,45,11,14,'B')
    x=43+round(7*sin(t*2*pi));y=18+round(5*cos(t*2*pi))
    line(c,[(24,47),(29,19),(x,y),(56,36)],'B',9)
    for a,b in [(24,47),(29,19),(x,y),(56,36)]:c.rect(a-4,b-4,9,9,'Y');c.rect(a-1,b-1,3,3,'D')
    line(c,[(56,36),(56,45),(50,49),(50,55)],'D',3);line(c,[(56,45),(62,49),(62,55)],'D',3)
    c.rect(51,55,11,10,'O');c.rect(43,7,30,4,'G');c.rect(43,13,22,3,'g')
    c.outline();return c


def frame_basic(f,n):
    c=Canvas();t=f/n
    # Foundational building blocks form a simple three-step structure.
    c.rect(9,53,62,18,'B');c.rect(9,66,62,5,'b')
    c.rect(14,32,24,21,'R');c.rect(14,48,24,5,'r')
    y=7+round(13*min(1,t*3));c.rect(41,y,24,21,'Y');c.rect(41,y+16,24,5,'y')
    line(c,[(42,53),(63,53)],'K',2)
    if t>.5:line(c,[(7,24),(12,29),(21,19)],'G',3)
    c.outline();return c


def frame_aware(f,n):
    c=Canvas();t=f/n
    # A pedestrian notices a hazard before stepping toward it.
    draw_portrait(c,25,15,shirt='C',shirt_sh='c',hair='H',expr='neutral')
    c.rect(33,32,5,5,'K')
    poly(c,[(60,22),(76,51),(44,51)],'Y');c.rect(58,30,4,12,'K');c.rect(58,45,4,3,'K')
    d=round(2*sin(t*2*pi));line(c,[(40,33+d),(45,32+d)],'O',2)
    if t>.3:line(c,[(56,63),(62,69),(73,57)],'G',3)
    c.outline();return c


def frame_careful(f,n):
    c=Canvas();t=f/n
    # Both hands gently carry a fragile glass without tipping it.
    poly(c,[(30,8),(50,8),(48,26),(44,37),(42,49),(52,54),(52,59),(28,59),(28,54),(38,49),(36,37),(32,26)],'C')
    poly(c,[(32,19),(48,19),(45,31),(40,35),(35,31)],'B');line(c,[(34,12),(34,21)],'W',3)
    d=round(sin(t*2*pi))
    poly(c,[(4,45+d),(13,38+d),(22,41+d),(31,48+d),(30,57+d),(19,58+d),(13,67+d),(4,67+d)],'S')
    poly(c,[(76,45+d),(67,38+d),(58,41+d),(49,48+d),(50,57+d),(61,58+d),(67,67+d),(76,67+d)],'E')
    c.outline();return c


def frame_careless(f,n):
    c=Canvas();t=f/n
    # An unattended cup is knocked off a table and spills.
    c.rect(3,47,45,6,'T');c.rect(8,53,5,23,'t');c.rect(40,53,5,23,'t')
    x=32+round(16*min(1,t*3));y=24+round(34*max(0,t-.3)/.7)
    poly(c,[(x,y),(x+18,y+4),(x+13,y+23),(x-2,y+20)],'B')
    line(c,[(x+17,y+6),(x+23,y+8),(x+22,y+16),(x+15,y+17)],'b',3)
    if t>.35:
        for i in range(3):
            yy=43+round((t-.35)*35)+i*4;xx=57+i*6
            c.rect(xx,yy,4,5,'C')
    if t>.75:poly(c,[(43,72),(53,68),(70,69),(76,74),(44,76)],'C')
    c.outline();return c


def frame_creative(f,n):
    c=Canvas();t=f/n
    # Ordinary coloured shapes are combined into an imaginative bird collage.
    c.rect(7,7,66,66,'W');c.rect(11,11,58,58,'L')
    poly(c,[(18,50),(24,38),(38,35),(51,44),(48,56),(33,61),(22,58)],'B')
    poly(c,[(22,44),(15,29),(34,42)],'P')
    poly(c,[(37,38),(40,24),(50,20),(58,26),(58,37),(51,44)],'G')
    poly(c,[(58,28),(67,32),(58,35)],'O');c.rect(51,27,4,4,'K')
    d=round(3*sin(t*2*pi));poly(c,[(27,42),(42,42-d),(37,53),(26,50)],'Y')
    line(c,[(34,59),(32,66),(26,66)],'T',2);line(c,[(43,58),(43,65),(49,65)],'T',2)
    c.outline();return c

ABILITY={
 'able':(frame_able,'A person uses a stool and successfully reaches a high shelf.'),
 'active':(frame_active,'A person energetically skips rope.'),
 'advanced':(frame_advanced,'A sophisticated robotic arm performs a precision assembly task.'),
 'basic':(frame_basic,'A simple structure is assembled from foundational geometric building blocks.'),
 'aware':(frame_aware,'A person notices a hazard and recognises it before proceeding.'),
 'careful':(frame_careful,'Two hands carry a fragile glass steadily and protectively.'),
 'careless':(frame_careless,'A cup is knocked from a table and spills after being left too close to the edge.'),
 'creative':(frame_creative,'Colourful geometric pieces form an original imaginative bird collage.'),
}
