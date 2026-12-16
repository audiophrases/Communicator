"""Individually authored school assessment and feedback animations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_exam(f,n):
    c=Canvas();t=f/n
    # An examination paper sits beside a clock showing time passing.
    c.rect(6,5,47,70,'N');c.rect(9,8,41,64,'W');c.rect(15,13,29,5,'D');c.rect(15,22,18,2,'N')
    for i in range(4):
        y=30+i*10;c.rect(15,y,4,4,'D');c.rect(23,y,20,2,'N');c.rect(23,y+5,16,2,'N')
    x,y=62,25;r=14
    poly(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(24)],'D');poly(c,[(x+round(11*cos(i*pi/12)),y+round(11*sin(i*pi/12))) for i in range(24)],'W')
    a=t*2*pi;line(c,[(x,y),(x+round(9*sin(a)),y-round(9*cos(a)))],'R',2);line(c,[(x,y),(x-5,y-3)],'D',2)
    d=round(4*sin(t*2*pi));line(c,[(56,70),(69,43+d)],'Y',5);poly(c,[(53,75),(54,66),(60,69)],'T');c.rect(53,73,3,3,'K');c.outline();return c


def frame_test(f,n):
    c=Canvas();t=f/n
    # A short multiple-choice test progressively records selected answers.
    c.rect(12,5,55,70,'B');c.rect(15,8,49,64,'W');c.rect(21,13,36,5,'D')
    for i in range(3):
        y=24+i*16;c.rect(20,y,35,3,'N')
        for j in range(3):
            x=22+j*14;c.rect(x,y+6,8,8,'D');c.rect(x+2,y+8,4,4,'W')
            if i<=int(t*3) and j==(1,0,2)[i]:c.rect(x+2,y+8,4,4,'B')
    d=round(3*sin(t*2*pi));line(c,[(65,61+d),(74,43+d)],'P',4);c.rect(63,61+d,3,4,'D');c.outline();return c


def frame_grade(f,n):
    c=Canvas();t=f/n
    # A marked school paper displays a numerical grade out of ten.
    c.rect(7,5,65,70,'N');c.rect(10,8,59,64,'W')
    for i in range(5):
        y=15+i*9;c.rect(16,y,23,2,'D');line(c,[(45,y),(49,y+4),(56,y-3)],'G',2)
    # The grade 8/10 is drawn with pixel strokes, not an external font.
    line(c,[(19,58),(19,49),(28,49),(28,66),(19,66),(19,58),(28,58)],'R',2)
    line(c,[(32,67),(40,49)],'R',2);line(c,[(44,53),(48,49),(48,66)],'R',2);line(c,[(54,49),(63,49),(63,66),(54,66),(54,49)],'R',2)
    d=round(2*sin(t*2*pi));line(c,[(14-d,45),(66+d,45),(66+d,70),(14-d,70),(14-d,45)],'O',2);c.outline();return c


def frame_mark(f,n):
    c=Canvas();t=f/n
    # A teacher marks written responses with ticks and crosses using a red pen.
    c.rect(6,5,52,70,'N');c.rect(9,8,46,64,'W')
    for i in range(4):
        y=15+i*14;c.rect(14,y,22,3,'D');c.rect(14,y+6,15,2,'N')
        if i<=int(t*4):
            if i==2:line(c,[(40,y),(49,y+9)],'R',3);line(c,[(49,y),(40,y+9)],'R',3)
            else:line(c,[(39,y+4),(43,y+8),(51,y-2)],'R',3)
    y=19+round(42*t);poly(c,[(55,y),(68,y-20),(75,y-16),(62,y+4)],'R');poly(c,[(55,y),(62,y+4),(51,y+8)],'N');c.rect(51,y+6,3,3,'D');c.outline();return c


def frame_feedback(f,n):
    c=Canvas();t=f/n
    # A pupil's work receives a constructive comment and a specific improvement suggestion.
    c.rect(5,9,47,64,'W');c.rect(5,9,47,5,'B')
    for y in range(21,64,7):c.rect(11,y,32,2,'D')
    c.rect(10,40,35,5,'Y');c.rect(12,41,27,2,'D')
    poly(c,[(42,6),(75,6),(75,30),(56,30),(46,39),(46,30),(42,30)],'C')
    line(c,[(49,15),(54,20),(64,11)],'G',3);c.rect(49,25,20,2,'D')
    d=round(4*sin(t*2*pi));line(c,[(68,40+d),(68,53+d),(48,53+d)],'O',2);poly(c,[(52,48+d),(43,53+d),(52,58+d)],'O')
    c.outline();return c


def frame_mistake(f,n):
    c=Canvas();t=f/n
    # An incorrect arithmetic result is identified by a red cross.
    c.rect(5,13,70,53,'W');c.rect(5,13,70,5,'N')
    # 2 + 2 = 5 is deliberately incorrect.
    for x in (11,31):line(c,[(x,27),(x+8,27),(x+8,34),(x,34),(x,42),(x+8,42)],'D',2)
    c.rect(22,33,7,2,'D');c.rect(25,30,2,8,'D');c.rect(43,32,8,2,'D');c.rect(43,37,8,2,'D')
    line(c,[(64,27),(56,27),(56,34),(64,34),(64,42),(56,42)],'R',2)
    d=round(2*sin(t*2*pi));line(c,[(53-d,23),(68+d,46)],'R',2);line(c,[(68+d,23),(53-d,46)],'R',2)
    c.rect(14,53,35,3,'N');c.rect(14,59,24,2,'N');c.outline();return c


def frame_correct(f,n):
    c=Canvas();t=f/n
    # A wrong answer is crossed out and replaced with the correct result.
    c.rect(6,8,68,64,'W');c.rect(6,8,68,5,'B')
    for x in (13,33):line(c,[(x,24),(x+8,24),(x+8,30),(x,30),(x,38),(x+8,38)],'D',2)
    c.rect(24,30,7,2,'D');c.rect(27,27,2,8,'D');c.rect(44,29,7,2,'D');c.rect(44,34,7,2,'D')
    line(c,[(65,24),(56,24),(56,30),(65,30),(65,38),(56,38)],'D',2)
    if t>.2:line(c,[(53,39),(68,22)],'R',3)
    if t>.45:line(c,[(57,46),(57,55),(67,55),(67,45),(67,65)],'G',3)
    if t>.7:line(c,[(34,53),(40,60),(50,47)],'G',3)
    c.outline();return c


def frame_correctly(f,n):
    c=Canvas();t=f/n
    # A key fits the matching lock and turns successfully; a check confirms correct execution.
    c.rect(42,19,30,50,'T');c.rect(45,22,24,44,'H');c.rect(45,36,14,18,'N');c.rect(50,39,5,10,'D')
    d=round(22*min(1,t*1.7));x=8+d
    line(c,[(x,44),(x+17,44),(x+17,52),(x,52),(x,44)],'Y',4);c.rect(x+17,46,20,5,'Y');c.rect(x+29,50,5,5,'y');c.rect(x+34,50,4,4,'Y')
    if t>.65:line(c,[(15,18),(22,25),(36,9)],'G',5)
    c.outline();return c

SCHOOL_ASSESSMENT={
 'exam':(frame_exam,'An examination paper beside a clock emphasizes a timed assessment.'),
 'test':(frame_test,'A multiple-choice test progressively records selected answers.'),
 'grade':(frame_grade,'A marked paper displays a numerical grade of eight out of ten.'),
 'mark':(frame_mark,'A teacher marks written answers with ticks and crosses.'),
 'feedback':(frame_feedback,'A constructive comment identifies a specific area for improvement.'),
 'mistake':(frame_mistake,'An incorrect arithmetic result is explicitly identified.'),
 'correct':(frame_correct,'A wrong answer is replaced with the correct result; correction sense.'),
 'correctly':(frame_correctly,'A matching key fits its lock and a check confirms correct execution.'),
}
