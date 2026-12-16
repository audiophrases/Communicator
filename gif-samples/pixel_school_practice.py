"""Individually authored practice, reading and writing concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_practice(f,n):
    c=Canvas();t=f/n
    # Successive handwriting practice rows show improvement through repetition.
    c.rect(6,5,68,70,'N');c.rect(9,8,62,64,'W');c.rect(15,13,35,4,'B')
    for i,y in enumerate((25,41,57)):
        line(c,[(14,y+10),(66,y+10)],'N',1)
        for j in range(3):
            x=19+j*16
            if i<=int(t*3):
                d=(j%2)*2 if i==0 else 0
                line(c,[(x,y+9),(x+5,y+d),(x+10,y+9)],'D',2);line(c,[(x+2,y+5),(x+8,y+5)],'D',1)
    if t>.7:line(c,[(57,17),(61,21),(69,12)],'G',3)
    c.outline();return c


def frame_practise(f,n):
    c=Canvas();t=f/n
    # A learner repeatedly attempts the same basketball shot to develop skill.
    c.rect(5,70,70,4,'T');c.rect(60,7,5,63,'D');c.rect(49,8,25,17,'W');c.rect(55,13,13,8,'R');c.rect(57,15,9,4,'W');line(c,[(49,26),(67,26)],'R',3);line(c,[(51,28),(55,39),(62,39),(65,28)],'N',1)
    c.rect(10,24,19,19,'E');c.rect(10,24,19,5,'h');c.rect(23,34,3,3,'K');c.rect(8,43,23,16,'B');line(c,[(13,59),(10,68)],'E',5);line(c,[(26,59),(30,68)],'E',5)
    p=(t*2)%1;d=round(8*sin(p*pi));line(c,[(28,45),(34,35-d),(39,29-d)],'E',5)
    x=39+round(21*p);y=29-round(17*sin(p*pi));poly(c,[(x-5,y-3),(x,y-6),(x+5,y-3),(x+6,y+3),(x,y+6),(x-6,y+3)],'O');line(c,[(x-5,y),(x+5,y)],'H',1);line(c,[(x,y-5),(x,y+5)],'H',1)
    c.outline();return c


def frame_repeat(f,n):
    c=Canvas();t=f/n
    # An identical pattern is reproduced three times, with each copy appearing in turn.
    for i,y in enumerate((8,32,56)):
        c.rect(9,y,62,17,'W');c.rect(9,y,62,2,'N')
        if i<=int(t*3):
            c.rect(16,y+5,9,9,'B');poly(c,[(36,y+4),(42,y+14),(30,y+14)],'R');c.rect(49,y+5,9,9,'G')
        if i<2:line(c,[(65,y+13),(72,y+13),(72,y+23)],'O',2);poly(c,[(68,y+20),(76,y+20),(72,y+26)],'O')
    c.outline();return c


def frame_copy(f,n):
    c=Canvas();t=f/n
    # A drawing on the left is reproduced exactly on a second sheet.
    for x in (5,43):c.rect(x,10,32,58,'N');c.rect(x+2,12,28,54,'W')
    c.rect(15,34,12,17,'B');poly(c,[(12,34),(21,24),(30,34)],'R');c.rect(19,43,5,8,'T')
    if t>.15:c.rect(53,34,12,17,'B')
    if t>.35:poly(c,[(50,34),(59,24),(68,34)],'R')
    if t>.55:c.rect(57,43,5,8,'T')
    d=round(2*sin(t*2*pi));poly(c,[(33,54+d),(43,54+d),(43,50+d),(50,59+d),(43,67+d),(43,63+d),(33,63+d)],'O')
    c.outline();return c


def frame_reading(f,n):
    c=Canvas();t=f/n
    # A reader's gaze follows lines of text in an open book.
    poly(c,[(21,7),(59,7),(65,17),(65,34),(55,43),(25,43),(15,34),(15,17)],'S');c.rect(19,7,42,7,'H');d=round(3*sin(t*2*pi));c.rect(27+d,26,5,4,'K');c.rect(47+d,26,5,4,'K');c.rect(17,43,46,24,'G')
    poly(c,[(6,37),(39,44),(74,37),(74,67),(40,75),(6,67)],'W');line(c,[(40,44),(40,75)],'N',2)
    for i in range(4):c.rect(12,46+i*5,21-i%2*4,2,'D');c.rect(47,46+i*5,21-i%2*4,2,'D')
    i=min(7,int(t*8));x=12 if i<4 else 47;y=46+(i%4)*5;c.rect(x,y+3,18,1,'O');c.outline();return c


def frame_writing(f,n):
    c=Canvas();t=f/n
    # A hand writes a continuous passage with a pen on lined paper.
    c.rect(5,6,70,68,'W');c.rect(5,6,70,4,'B');c.rect(16,12,1,59,'R')
    for y in range(23,70,10):c.rect(8,y,64,1,'C')
    for y in (19,29):
        for x,w in ((21,12),(37,14),(55,10)):c.rect(x,y,w,2,'D')
    d=round(34*min(1,t*1.7));c.rect(21,39,d+1,2,'D');x=21+d
    poly(c,[(x,39),(x+10,17),(x+15,20),(x+5,42)],'B');poly(c,[(x,39),(x+5,42),(x-2,45)],'N');c.rect(x-2,43,3,3,'K')
    poly(c,[(x+3,24),(x+8,18),(x+17,19),(x+21,28),(x+17,36),(x+10,35),(x+7,28)],'S');c.outline();return c


def frame_type(f,n):
    c=Canvas();t=f/n
    # A computer keyboard receives keystrokes, producing text on the screen.
    c.rect(10,5,60,32,'D');c.rect(13,8,54,24,'W');c.rect(17,12,37,3,'B');c.rect(17,19,23,2,'D');c.rect(17,25,round(34*t)+1,2,'D');c.rect(19+round(34*t),24,2,4,'B')
    poly(c,[(12,38),(68,38),(76,68),(4,68)],'N')
    active=(3,8,1,12,5)[min(4,int(t*5))]
    for i in range(3):
        for j in range(7):c.rect(13+j*8,42+i*7,6,5,'C' if i*7+j==active else 'D')
    c.rect(27,63,26,3,'D');c.outline();return c


def frame_note(f,n):
    c=Canvas();t=f/n
    # A brief handwritten note is kept on a small sheet, with a folded corner.
    c.rect(13,9,54,63,'Y');c.rect(17,13,46,4,'L');c.rect(22,25,35,3,'D');c.rect(22,33,27,3,'D');c.rect(22,41,31,3,'D')
    d=round(17*min(1,t*1.7));c.rect(22,49,d+1,3,'D');poly(c,[(53,72),(67,58),(67,72)],'y');c.rect(33,5,14,9,'B');c.rect(37,6,6,4,'C')
    c.outline();return c

SCHOOL_PRACTICE={
 'practice':(frame_practice,'Repeated handwriting exercises show increasingly consistent results.'),
 'practise':(frame_practise,'A learner repeatedly attempts a basketball shot to improve their skill.'),
 'repeat':(frame_repeat,'An identical sequence is reproduced three times.'),
 'copy':(frame_copy,'A drawing is reproduced exactly on another sheet of paper.'),
 'reading':(frame_reading,'A reader follows lines of text in an open book.'),
 'writing':(frame_writing,'A hand writes a continuous passage on lined paper.'),
 'type':(frame_type,'Keystrokes produce written text on a computer screen.'),
 'note':(frame_note,'A small handwritten note contains a brief message.'),
}
