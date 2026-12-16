"""Individually authored expression and remaining school activity scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_opinion(f,n):
    c=Canvas();t=f/n
    # Two people express different personal preferences about the same object.
    for i,(x,col,skin,hair) in enumerate(((18,'B','E','h'),(62,'G','S','H'))):
        c.rect(x-9,38,19,19,skin);c.rect(x-9,38,19,5,hair);c.rect(x-5,48,3,3,'K');c.rect(x+3,48,3,3,'K');c.rect(x-12,57,25,17,col)
    c.rect(34,39,12,22,'P');c.rect(36,42,8,7,'W');c.rect(36,52,7,2,'N')
    for x in (5,45):poly(c,[(x,5),(x+30,5),(x+30,25),(x+18,25),(x+14,34),(x+10,25),(x,25)],'W')
    if t<.5:line(c,[(12,15),(18,21),(29,10)],'G',4)
    else:line(c,[(52,15),(68,15)],'R',4)
    c.outline();return c


def frame_statement(f,n):
    c=Canvas();t=f/n
    # A speaker makes a definite assertion, represented by a declarative sentence ending in a period.
    c.rect(8,21,26,27,'E');c.rect(8,21,26,7,'h');c.rect(26,35,4,4,'K');c.rect(6,48,30,26,'B')
    poly(c,[(35,5),(75,5),(75,33),(48,33),(37,43),(40,33),(35,33)],'W')
    c.rect(41,12,27,3,'D');c.rect(41,20,20,3,'D');c.rect(64,20,4,4,'D')
    d=round(2*sin(t*4*pi));c.rect(27,42-d,7,3+abs(d),'K');line(c,[(33,55),(43,49),(50,49)],'E',5)
    c.outline();return c


def frame_comment(f,n):
    c=Canvas();t=f/n
    # A short comment is attached to an existing piece of work.
    c.rect(6,5,50,68,'N');c.rect(9,8,44,62,'W');c.rect(15,13,31,5,'B')
    for y in range(25,65,7):c.rect(15,y,30-(y%3)*3,2,'D')
    c.rect(14,39,33,5,'Y');c.rect(16,40,27,2,'D')
    poly(c,[(40,9),(75,9),(75,33),(53,33),(43,40),(46,33),(40,33)],'C')
    for i,w in enumerate((25,19,12)):
        if t>.12+i*.19:c.rect(45,15+i*5,w,2,'D')
    c.outline();return c


def frame_topic(f,n):
    c=Canvas();t=f/n
    # Several related details are grouped around a single central subject: a tree.
    c.rect(29,25,22,32,'W');c.rect(38,42,5,12,'H');poly(c,[(32,40),(32,34),(40,29),(48,34),(48,40),(40,46)],'G')
    for i,(x,y,col) in enumerate(((7,8,'B'),(53,8,'G'),(7,57,'P'),(53,57,'O'))):
        c.rect(x,y,20,15,col);c.rect(x+4,y+4,12,2,'W');c.rect(x+4,y+9,8,2,'W')
        if i<=int(t*4):line(c,[(40,41),(x+10,y+7)],'N',2)
    c.rect(29,25,22,32,'W');c.rect(38,42,5,12,'H');poly(c,[(32,40),(32,34),(40,29),(48,34),(48,40),(40,46)],'G')
    c.outline();return c


def frame_survey(f,n):
    c=Canvas();t=f/n
    # Responses from several people are collected into a shared questionnaire.
    c.rect(30,5,44,69,'B');c.rect(33,8,38,63,'W');c.rect(40,13,24,5,'D')
    for i,y in enumerate((26,41,56)):
        c.rect(39,y,7,7,'N');c.rect(41,y+2,3,3,'W');c.rect(51,y,15,2,'D');c.rect(51,y+5,10,2,'N')
        if i<=int(t*3):line(c,[(39,y+3),(42,y+6),(48,y-2)],'G',2)
    for i,y in enumerate((9,32,55)):
        c.rect(8,y,14,13,('E','S','S')[i]);c.rect(8,y,14,4,('h','H','A')[i]);c.rect(11,y+7,3,2,'K');c.rect(18,y+7,3,2,'K');c.rect(6,y+13,18,6,('P','G','O')[i]);line(c,[(24,y+10),(33,y+10)],'O' if i==min(2,int(t*3)) else 'N',2)
    c.outline();return c


def frame_narrative(f,n):
    c=Canvas();t=f/n
    # An illustrated written narrative links beginning, development and ending in order.
    c.rect(7,5,66,70,'W');c.rect(7,5,66,5,'P')
    for i,y in enumerate((15,35,55)):
        c.rect(12,y,21,15,'C');c.rect(12,y+11,21,4,'G');x=15+i*5;c.rect(x,y+3,5,5,'S');c.rect(x,y+8,5,6,'R');c.rect(39,y+2,28,2,'D');c.rect(39,y+7,23,2,'N');c.rect(39,y+12,26,2,'N')
        if i==min(2,int(t*3)):line(c,[(10,y-2),(69,y-2),(69,y+17),(10,y+17),(10,y-2)],'O',2)
    c.outline();return c


def frame_cooking(f,n):
    c=Canvas();t=f/n
    # Cooking as an activity: ingredients are prepared in a saucepan on a stove.
    c.rect(6,60,68,14,'D');c.rect(12,65,6,5,'R');c.rect(24,65,6,5,'N');c.rect(52,65,6,5,'N')
    poly(c,[(15,33),(60,33),(57,55),(50,60),(25,60),(18,55)],'N');c.rect(12,33,51,5,'D');c.rect(60,40,15,5,'D');c.rect(21,29,33,6,'O')
    d=round(5*sin(t*2*pi));line(c,[(40+d,31),(49+d,7)],'H',4)
    for i,x in enumerate((24,37,51)):
        y=19-int((t*15+i*5)%13);line(c,[(x,y+7),(x-3,y+3),(x+1,y)],'C',2)
    c.rect(7,12,9,10,'R');c.rect(10,9,3,4,'G');poly(c,[(64,17),(72,10),(76,17),(71,25)],'G')
    c.outline();return c


def frame_shopping(f,n):
    c=Canvas();t=f/n
    # A shopper selects goods from a shop shelf and places them into a shopping trolley.
    c.rect(5,7,30,43,'T');c.rect(7,25,26,4,'H');c.rect(7,45,26,4,'H')
    for x,col in ((10,'R'),(20,'B')):c.rect(x,12,8,13,col);c.rect(x+2,9,4,3,'N');c.rect(x,34,8,11,'G')
    c.rect(49,9,20,20,'S');c.rect(49,9,20,5,'H');c.rect(53,20,4,4,'K');c.rect(47,29,24,26,'P')
    poly(c,[(28,43),(62,43),(57,62),(34,62)],'C');line(c,[(62,43),(68,35),(74,35)],'D',3);line(c,[(34,62),(33,68),(59,68)],'D',3);c.rect(33,69,7,6,'D');c.rect(52,69,7,6,'D')
    d=round(18*min(1,t*1.7));x=23+d;y=18+d;c.rect(x,y,8,12,'Y');line(c,[(48,34),(43,29),(x+5,y+5)],'S',4)
    c.outline();return c

SCHOOL_EXPRESSION={
 'opinion':(frame_opinion,'Two people express different personal preferences about the same book.'),
 'statement':(frame_statement,'A speaker makes a definite assertion represented by a sentence ending in a period.'),
 'comment':(frame_comment,'A short comment appears beside a highlighted passage.'),
 'topic':(frame_topic,'Related details are grouped around one central subject.'),
 'survey':(frame_survey,'Responses from multiple people are collected in a questionnaire.'),
 'narrative':(frame_narrative,'An illustrated written narrative links three successive events.'),
 'cooking':(frame_cooking,'Ingredients are prepared in a saucepan on a stove.'),
 'shopping':(frame_shopping,'A shopper selects goods and places them into a trolley.'),
}
