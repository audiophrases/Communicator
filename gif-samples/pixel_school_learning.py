"""Individually authored learning and education concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_lesson(f,n):
    c=Canvas();t=f/n
    # A teacher demonstrates a concept while two pupils follow the lesson.
    c.rect(23,5,51,32,'T');c.rect(26,8,45,26,'g');c.rect(31,13,11,11,'W');c.rect(50,13,15,3,'W');c.rect(50,20,11,3,'W')
    c.rect(8,12,15,17,'E');c.rect(8,12,15,5,'h');c.rect(18,21,3,3,'K');c.rect(6,29,19,23,'B');line(c,[(11,52),(11,69)],'D',5);line(c,[(20,52),(20,69)],'D',5)
    d=round(4*sin(t*2*pi));line(c,[(22,32),(30,26),(34,22+d)],'E',4);line(c,[(34,22+d),(45,12+d)],'T',2)
    for x,col,hair in ((38,'P','H'),(62,'G','A')):
        c.rect(x-7,44,15,14,hair);c.rect(x-10,58,21,13,col);c.rect(x-13,70,26,5,'T');c.rect(x-7,67,14,4,'W')
    c.outline();return c


def frame_class(f,n):
    c=Canvas();t=f/n
    # A class of pupils is assembled together, with one pupil volunteering an answer.
    c.rect(8,5,64,10,'g');c.rect(17,9,46,2,'W')
    for i,(x,y) in enumerate(((15,23),(40,23),(65,23),(15,52),(40,52),(65,52))):
        skin=('S','E')[i%2];col=('B','G','P')[i%3];c.rect(x-7,y,15,13,skin);c.rect(x-7,y,15,4,('H','h','A')[i%3]);c.rect(x-4,y+7,3,3,'K');c.rect(x+3,y+7,3,3,'K');c.rect(x-9,y+13,19,11,col)
        c.rect(x-11,y+23,23,4,'T')
    d=round(8*min(1,t*1.7));line(c,[(48,39),(51,31),(51,29-d)],'S',4)
    c.outline();return c


def frame_course(f,n):
    c=Canvas();t=f/n
    # A course consists of successive scheduled lessons progressing toward completion.
    for i,(x,y) in enumerate(((6,9),(43,9),(6,45),(43,45))):
        c.rect(x,y,31,27,'N');c.rect(x+2,y+2,27,23,'W');c.rect(x+2,y+2,27,5,'B')
        c.rect(x+7,y-3,3,8,'D');c.rect(x+21,y-3,3,8,'D');c.rect(x+7,y+12,16,2,'N');c.rect(x+7,y+17,10,2,'N')
        if i<=int(t*4):line(c,[(x+16,y+18),(x+21,y+23),(x+28,y+12)],'G',3)
    poly(c,[(35,19),(40,19),(40,16),(44,22),(40,28),(40,25),(35,25)],'O');poly(c,[(37,54),(42,54),(42,51),(46,57),(42,63),(42,60),(37,60)],'O')
    line(c,[(59,36),(59,40),(20,40),(20,45)],'O',2)
    c.outline();return c


def frame_subject(f,n):
    c=Canvas();t=f/n
    # Three distinct subjects appear as separate school books; one is selected.
    for x,col in ((6,'B'),(30,'G'),(54,'P')):
        c.rect(x,15,20,54,col);c.rect(x+2,19,3,46,'W');c.rect(x+5,23,12,29,'L');c.rect(x+4,65,14,3,'N')
    c.rect(14,32,8,2,'D');c.rect(17,29,2,8,'D');c.rect(14,42,8,2,'D')
    poly(c,[(37,45),(35,35),(40,30),(45,35),(43,45)],'G');line(c,[(40,34),(40,48)],'g',2)
    poly(c,[(60,36),(65,31),(70,36),(70,47),(60,47)],'T');c.rect(64,39,3,8,'D')
    x=(16,40,64)[min(2,int(t*3))];poly(c,[(x-4,3),(x+4,3),(x+4,7),(x+8,7),(x,15),(x-8,7),(x-4,7)],'O')
    c.outline();return c


def frame_homework(f,n):
    c=Canvas();t=f/n
    # Homework is completed at home after the school day.
    poly(c,[(5,26),(21,9),(38,26)],'R');c.rect(8,26,27,29,'T');c.rect(12,31,8,9,'C');c.rect(24,38,7,17,'H')
    c.rect(43,7,29,25,'N');c.rect(46,10,23,19,'W');line(c,[(57,13),(57,20),(64,20)],'D',2)
    c.rect(8,60,64,9,'T');poly(c,[(20,38),(40,43),(60,38),(60,61),(40,66),(20,61)],'W');line(c,[(40,43),(40,66)],'N',2)
    for i in range(3):c.rect(24,45+i*5,12,2,'D');c.rect(44,45+i*5,12,2,'N')
    d=round(10*t);line(c,[(45+d,54),(52+d,38)],'Y',4);c.rect(44+d,54,3,3,'K')
    c.outline();return c


def frame_assignment(f,n):
    c=Canvas();t=f/n
    # A task brief specifies a deliverable and a deadline; the pupil completes its steps.
    c.rect(8,9,48,65,'B');c.rect(12,13,40,57,'W');c.rect(21,5,22,10,'N');c.rect(17,21,30,5,'D')
    for i in range(3):
        y=33+i*11;c.rect(17,y,7,7,'N');c.rect(19,y+2,3,3,'W');c.rect(29,y,17,2,'D');c.rect(29,y+4,12,2,'N')
        if i<=int(t*3):line(c,[(17,y+3),(21,y+6),(27,y-2)],'G',2)
    c.rect(56,15,20,23,'W');c.rect(56,15,20,5,'R');c.rect(60,12,3,7,'D');c.rect(69,12,3,7,'D');c.rect(62,25,9,8,'Y')
    d=round(3*sin(t*2*pi));line(c,[(60,70),(69,49+d)],'Y',4);c.rect(59,70,3,3,'K');c.outline();return c


def frame_learning(f,n):
    c=Canvas();t=f/n
    # A learner acquires a concept, shown by progressively filling a knowledge diagram.
    poly(c,[(26,27),(54,27),(62,36),(62,48),(54,56),(26,56),(18,48),(18,36)],'E');c.rect(22,27,36,7,'h');c.rect(30,41,4,4,'K');c.rect(46,41,4,4,'K');line(c,[(32,50),(40,53),(48,50)],'K',2)
    c.rect(19,56,42,18,'G');poly(c,[(8,5),(39,10),(72,5),(72,20),(40,25),(8,20)],'W');line(c,[(40,10),(40,25)],'N',2)
    for i in range(3):c.rect(14,10+i*3,19,2,'N');c.rect(47,10+i*3,19,2,'N')
    for i in range(3):
        if i<=int(t*4):c.rect(30+i*8,18+i*2,5,5,'Y')
    line(c,[(40,22),(40,34)],'O',2);poly(c,[(35,31),(45,31),(40,39)],'O');c.outline();return c


def frame_education(f,n):
    c=Canvas();t=f/n
    # A sequence from schoolbooks to graduation represents a broader educational journey.
    c.rect(8,42,35,10,'B');c.rect(12,32,36,10,'G');c.rect(6,22,35,10,'P');c.rect(11,24,27,5,'W');c.rect(16,34,29,5,'W');c.rect(13,44,27,5,'W')
    poly(c,[(42,19),(59,11),(76,19),(59,27)],'D');poly(c,[(48,23),(70,23),(70,34),(59,38),(48,34)],'D');line(c,[(74,20),(74,34)],'Y',2);c.rect(72,33,5,7,'Y')
    line(c,[(12,64),(67,64)],'N',4);d=round(54*min(1,t*1.6));line(c,[(12,64),(12+d,64)],'G',4);poly(c,[(62,57),(73,64),(62,71)],'G')
    c.outline();return c

SCHOOL_LEARNING={
 'lesson':(frame_lesson,'A teacher demonstrates a concept while pupils follow a lesson.'),
 'class':(frame_class,'A class of pupils sits together, with one pupil volunteering an answer.'),
 'course':(frame_course,'A sequence of scheduled lessons progresses toward completion.'),
 'subject':(frame_subject,'Different school subjects are represented by distinct textbooks.'),
 'homework':(frame_homework,'A school exercise is completed at home after the school day.'),
 'assignment':(frame_assignment,'A task brief contains a deliverable, deadline and completion steps.'),
 'learning':(frame_learning,'A learner acquires knowledge from an open book.'),
 'education':(frame_education,'Schoolbooks and graduation illustrate an educational journey.'),
}
