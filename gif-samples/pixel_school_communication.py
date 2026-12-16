"""Individually authored educational communication scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_explain(f,n):
    c=Canvas();t=f/n
    # A person explains how separate components fit together in a diagram.
    c.rect(6,15,23,24,'E');c.rect(6,15,23,6,'h');c.rect(21,27,4,4,'K');c.rect(4,39,27,34,'B')
    c.rect(34,6,42,60,'N');c.rect(37,9,36,54,'W')
    c.rect(42,15,12,12,'G');c.rect(57,15,12,12,'B');line(c,[(48,29),(48,35),(55,40),(63,35),(63,29)],'D',2)
    c.rect(49,44,14,14,'P');c.rect(52,47,8,8,'G')
    d=round(4*sin(t*2*pi));line(c,[(27,44),(33,33),(40,32+d)],'E',5);line(c,[(40,32+d),(52,40+d)],'T',2)
    c.outline();return c


def frame_explanation(f,n):
    c=Canvas();t=f/n
    # An illustrated explanation connects the cause of an event with its result.
    c.rect(7,5,66,70,'W');c.rect(7,5,66,6,'B')
    poly(c,[(14,26),(14,20),(22,15),(35,15),(42,21),(42,26)],'N')
    for i,x in enumerate((18,28,38)):
        y=28+int((t*12+i*4)%10);line(c,[(x,y),(x-2,y+5)],'B',2)
    line(c,[(45,28),(63,28),(63,44)],'O',3);poly(c,[(57,40),(69,40),(63,49)],'O')
    poly(c,[(15,51),(35,45),(55,51),(63,57),(55,63),(20,63),(12,57)],'C')
    c.rect(17,68,46,2,'N');c.outline();return c


def frame_describe(f,n):
    c=Canvas();t=f/n
    # A speaker observes a distinctive object and describes its colour, shape and size.
    c.rect(7,22,25,26,'S');c.rect(7,22,25,7,'H');c.rect(24,36,4,4,'K');c.rect(26,42,6,3,'K');c.rect(5,48,29,25,'G')
    poly(c,[(46,38),(53,31),(66,31),(73,38),(73,57),(66,65),(53,65),(46,57)],'R');c.rect(55,35,5,25,'r');c.rect(60,40,9,5,'M')
    poly(c,[(36,5),(75,5),(75,26),(48,26),(37,34),(40,26),(36,26)],'W')
    c.rect(41,11,7,9,'R');c.rect(53,11,7,9,'R');c.rect(65,8,3,14,'D');c.rect(62,8,9,2,'D');c.rect(62,20,9,2,'D')
    d=round(3*sin(t*2*pi));line(c,[(31,53),(41,47),(47,45+d)],'S',5)
    c.outline();return c


def frame_description(f,n):
    c=Canvas();t=f/n
    # A written description identifies the visible characteristics of a pictured bird.
    c.rect(6,5,68,70,'W');c.rect(6,5,68,5,'B');c.rect(12,15,28,28,'C')
    poly(c,[(18,32),(23,24),(30,24),(35,30),(38,37),(24,39)],'G');c.rect(29,20,8,9,'Y');c.rect(34,22,2,2,'K');poly(c,[(37,24),(41,27),(37,28)],'O')
    line(c,[(24,39),(22,42),(35,42)],'H',2)
    for i,(y,col) in enumerate(((18,'G'),(27,'Y'),(36,'O'))):c.rect(45,y,5,5,col);c.rect(54,y+1,14,2,'D');c.rect(54,y+4,10,1,'N')
    for y in range(50,69,6):c.rect(12,y,54,2,'D')
    d=round(3*sin(t*2*pi));line(c,[(42,19+d),(42,41+d),(70,41+d)],'O',2)
    c.outline();return c


def frame_discuss(f,n):
    c=Canvas();t=f/n
    # Two participants exchange contrasting ideas about the same topic.
    for x,col,skin,hair in ((18,'B','E','h'),(62,'G','S','A')):
        c.rect(x-9,34,19,19,skin);c.rect(x-9,34,19,5,hair);c.rect(x-5,44,3,3,'K');c.rect(x+3,44,3,3,'K');c.rect(x-12,53,25,20,col)
    poly(c,[(5,5),(35,5),(35,24),(21,24),(16,31),(16,24),(5,24)],'W');poly(c,[(45,5),(75,5),(75,24),(64,24),(59,31),(59,24),(45,24)],'W')
    if t<.5:line(c,[(11,15),(17,20),(29,10)],'G',3)
    else:line(c,[(53,10),(68,20)],'R',3);line(c,[(68,10),(53,20)],'R',3)
    d=round(3*sin(t*2*pi));line(c,[(29,58),(37,47+d)],'E',5);line(c,[(51,58),(43,47-d)],'S',5)
    c.outline();return c


def frame_discussion(f,n):
    c=Canvas();t=f/n
    # A small discussion group exchanges turns around a table.
    for i,(x,y,col,skin) in enumerate(((10,29,'B','E'),(40,17,'P','S'),(69,29,'G','S'))):
        c.rect(x-7,y,15,15,skin);c.rect(x-7,y,15,5,('h','A','H')[i]);c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');c.rect(x-9,y+15,19,22,col)
    poly(c,[(16,50),(64,50),(74,62),(64,74),(16,74),(6,62)],'T');c.rect(28,55,24,12,'W')
    x=(10,40,69)[min(2,int(t*3))];y=3 if x==40 else 9;xx=max(4,min(54,x-10))
    poly(c,[(xx,y),(xx+22,y),(xx+22,y+12),(xx+12,y+12),(x,y+18),(xx+7,y+12),(xx,y+12)],'W');c.rect(xx+4,y+4,14,2,'B');c.rect(xx+4,y+8,9,2,'N')
    c.outline();return c


def frame_conversation(f,n):
    c=Canvas();t=f/n
    # A friendly everyday conversation alternates between two speakers.
    for x,col,skin,hair in ((19,'P','S','H'),(61,'B','E','h')):
        poly(c,[(x-9,30),(x+9,30),(x+13,37),(x+13,49),(x+7,56),(x-7,56),(x-13,49),(x-13,37)],skin);c.rect(x-10,30,20,6,hair);c.rect(x-5,43,3,3,'K');c.rect(x+3,43,3,3,'K');c.rect(x-12,56,25,17,col)
        line(c,[(x-5,50),(x,53),(x+5,50)],'K',1)
    for i,x in enumerate((5,45)):
        active=(t<.5)==(i==0);col='W' if active else 'N';poly(c,[(x,5),(x+30,5),(x+30,21),(x+18,21),(x+14,28),(x+10,21),(x,21)],col)
        if active:
            for j in range(3):c.rect(x+6+j*7,11,4,4,'G' if (f//3)%3==j else 'D')
    c.outline();return c


def frame_dialogue(f,n):
    c=Canvas();t=f/n
    # Written dialogue alternates between distinct speakers in a script.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W')
    for i in range(4):
        y=14+i*14;x=16 if i%2==0 else 34;col='B' if i%2==0 else 'P';c.rect(x,y,7,7,col);c.rect(x+11,y,16,2,'D');c.rect(x+11,y+4,12,2,'N');c.rect(x+11,y+8,17,2,'N')
        if i==min(3,int(t*4)):line(c,[(x-3,y-2),(x+30,y-2),(x+30,y+11),(x-3,y+11),(x-3,y-2)],'O',2)
    c.outline();return c

SCHOOL_COMMUNICATION={
 'explain':(frame_explain,'A person explains how separate components fit together in a diagram.'),
 'explanation':(frame_explanation,'An illustrated cause-and-effect explanation connects rain to a puddle.'),
 'describe':(frame_describe,'A speaker describes an object using its colour, shape and size.'),
 'description':(frame_description,'A written description identifies a pictured bird’s visible characteristics.'),
 'discuss':(frame_discuss,'Two participants exchange contrasting ideas about the same topic.'),
 'discussion':(frame_discussion,'A discussion group takes turns contributing ideas around a shared table.'),
 'conversation':(frame_conversation,'Two people alternate speaking during a friendly everyday conversation.'),
 'dialogue':(frame_dialogue,'A written dialogue alternates between distinct speakers in a script.'),
}
