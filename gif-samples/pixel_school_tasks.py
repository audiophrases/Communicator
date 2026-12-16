"""Individually authored school tasks and study activities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_exercise(f,n):
    c=Canvas();t=f/n
    # One practice exercise presents a pattern with a missing final element.
    c.rect(6,8,68,64,'B');c.rect(9,12,62,56,'W');c.rect(15,18,39,4,'D')
    for i,x in enumerate((16,30,44)):
        if i%2==0:c.rect(x,32,10,10,'R')
        else:poly(c,[(x+5,30),(x+11,42),(x-1,42)],'G')
    c.rect(58,30,10,14,'N');c.rect(60,32,6,10,'W')
    if t>.5:poly(c,[(63,32),(67,42),(59,42)],'G')
    c.rect(17,54,10,10,'R');poly(c,[(39,52),(45,64),(33,64)],'G')
    d=round(4*sin(t*2*pi));line(c,[(52,63),(52,54-d),(61,48-d)],'O',2);poly(c,[(56,47-d),(66,44-d),(63,54-d)],'O')
    c.outline();return c


def frame_project(f,n):
    c=Canvas();t=f/n
    # A school project develops from a plan into a constructed model.
    c.rect(5,7,30,41,'W');c.rect(5,7,30,5,'B');c.rect(10,17,20,2,'D');c.rect(10,23,17,2,'N');line(c,[(11,39),(20,28),(29,39),(11,39)],'G',2)
    c.rect(40,65,35,7,'T');c.rect(44,40,27,25,'C');c.rect(48,49,7,8,'B');c.rect(60,51,7,14,'H')
    d=round(13*(1-min(1,t*1.7)));poly(c,[(40,40-d),(57,25-d),(75,40-d)],'R')
    line(c,[(16,54),(35,54),(35,48)],'O',3);poly(c,[(30,49),(35,42),(40,49)],'O')
    if t>.6:line(c,[(12,64),(18,70),(29,57)],'G',3)
    c.outline();return c


def frame_presentation(f,n):
    c=Canvas();t=f/n
    # A pupil presents information using a projected slide and an audience.
    c.rect(30,5,45,43,'D');c.rect(33,8,39,37,'W');c.rect(37,13,31,4,'B')
    for i,h in enumerate((9,15,21)):c.rect(39+i*9,39-h,6,h,('G','O','P')[i])
    c.rect(7,15,18,20,'S');c.rect(7,15,18,6,'H');c.rect(18,26,4,4,'K');c.rect(5,35,22,25,'G')
    d=round(3*sin(t*2*pi));line(c,[(24,39),(33,35),(38+d,29)],'S',5);line(c,[(37+d,29),(47+d,20)],'D',2)
    for x,hair,col in ((16,'h','B'),(40,'A','P'),(64,'H','C')):c.rect(x-8,57,17,14,hair);c.rect(x-11,71,23,6,col)
    c.outline();return c


def frame_study(f,n):
    c=Canvas();t=f/n
    # A learner reviews a textbook using a desk lamp and highlights a passage.
    c.rect(10,12,25,24,'E');c.rect(10,12,25,6,'h');c.rect(26,24,4,4,'K');c.rect(8,36,29,25,'B')
    c.rect(5,63,70,8,'T');line(c,[(64,17),(72,32),(72,61)],'D',3);poly(c,[(48,19),(58,8),(68,19),(65,25),(47,25)],'Y');c.rect(61,60,14,4,'D')
    poly(c,[(24,43),(44,47),(65,42),(65,63),(44,67),(24,63)],'W');line(c,[(44,47),(44,67)],'N',2)
    for y in (50,55,60):c.rect(28,y,12,2,'N');c.rect(48,y,13,2,'D')
    x=49+round(10*min(1,t*1.7));c.rect(48,53,x-47,5,'Y');line(c,[(34,42),(43,49),(x,55)],'E',5);line(c,[(x,55),(x+6,44)],'O',3)
    c.outline();return c


def frame_revise(f,n):
    c=Canvas();t=f/n
    # Previously learned material is reviewed by flipping a flashcard to recall the answer.
    c.rect(10,11,53,50,'N');c.rect(15,16,53,50,'C');c.rect(19,20,45,42,'B')
    width=max(4,round(46*abs(cos(t*pi))));x=42-width//2;c.rect(x,20,width,42,'W')
    if width>24:
        if t<.5:
            line(c,[(36,31),(36,26),(47,26),(51,31),(51,36),(43,42),(43,47)],'D',3);c.rect(41,52,5,5,'D')
        else:line(c,[(32,40),(39,48),(54,31)],'G',4)
    line(c,[(6,63),(6,71),(65,71)],'O',3);poly(c,[(61,66),(71,71),(61,76)],'O');c.outline();return c


def frame_hand_in(f,n):
    c=Canvas();t=f/n
    # A pupil hands a completed assignment to a teacher across the desk.
    c.rect(7,10,22,23,'E');c.rect(7,10,22,6,'h');c.rect(22,22,4,4,'K');c.rect(5,33,26,39,'G')
    c.rect(51,6,23,26,'S');c.rect(51,6,23,6,'H');c.rect(55,20,4,4,'K');c.rect(49,32,27,32,'B')
    c.rect(43,58,33,8,'T');c.rect(48,66,5,9,'H');c.rect(69,66,5,9,'H')
    d=round(16*min(1,t*1.7));x=26+d;poly(c,[(x,35),(x+18,31),(x+21,52),(x+3,56)],'W');c.rect(x+5,39,10,2,'N');c.rect(x+5,44,12,2,'N');line(c,[(x+6,49),(x+10,52),(x+15,46)],'G',2)
    line(c,[(25,41),(x,49)],'E',6);line(c,[(54,38),(53,44),(x+20,47)],'S',6);c.outline();return c


def frame_concentrate(f,n):
    c=Canvas();t=f/n
    # A learner focuses on a single puzzle while surrounding distractions fade.
    poly(c,[(25,8),(55,8),(64,19),(64,36),(55,45),(25,45),(16,36),(16,19)],'S');c.rect(20,8,40,7,'H');c.rect(28,26,5,4,'K');c.rect(47,26,5,4,'K');line(c,[(27,22),(34,24)],'K',2);line(c,[(46,24),(53,22)],'K',2);c.rect(17,45,46,22,'P')
    c.rect(28,53,24,20,'W');c.rect(31,56,8,6,'B');c.rect(41,56,8,6,'G');c.rect(31,64,8,6,'Y');c.rect(41,64,8,6,'R')
    d=round(7*(1-min(1,t*1.7)));line(c,[(24-d,49-d),(56+d,49-d),(56+d,76),(24-d,76),(24-d,49-d)],'O',2)
    if t<.45:c.rect(5,17,8,9,'N');c.rect(67,14,8,9,'N');c.rect(5,39,7,10,'N');c.rect(68,39,7,10,'N')
    c.outline();return c


def frame_complete(f,n):
    c=Canvas();t=f/n
    # A missing puzzle piece slides into place, completing the whole picture.
    c.rect(7,17,55,55,'N');c.rect(10,20,49,49,'W');c.rect(12,22,22,22,'B');c.rect(35,22,22,22,'G');c.rect(12,45,22,22,'Y');c.rect(35,45,22,22,'n')
    c.rect(31,30,7,8,'B');c.rect(21,41,7,8,'Y');c.rect(43,41,7,8,'G')
    d=round(14*(1-min(1,t*1.7)));x=35+d;y=45-d;poly(c,[(x,y),(x+22,y),(x+22,y+22),(x,y+22),(x,y+14),(x-4,y+14),(x-4,y+8),(x,y+8)],'R')
    if t>.65:line(c,[(62,10),(67,15),(76,4)],'G',3)
    c.outline();return c

SCHOOL_TASKS={
 'exercise':(frame_exercise,'A practice exercise asks the learner to complete a simple pattern.'),
 'project':(frame_project,'A school project develops from a plan into a constructed model.'),
 'presentation':(frame_presentation,'A pupil presents information to an audience using a projected slide.'),
 'study':(frame_study,'A learner studies a textbook and highlights a passage beneath a desk lamp.'),
 'revise':(frame_revise,'A flashcard is flipped to review previously learned material.'),
 'hand in':(frame_hand_in,'A pupil hands a completed assignment to a teacher.'),
 'concentrate':(frame_concentrate,'A learner focuses on one puzzle while distractions fade.'),
 'complete':(frame_complete,'A missing puzzle piece slides into place to complete the whole.'),
}
