"""Individually authored job application and contractual illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit,calendar_card
from math import sin,pi,cos


def frame_cv(f,n):
    c=Canvas();t=f/n
    # A curriculum vitae contains a profile, employment history and qualifications.
    c.rect(12,5,56,69,'W');c.rect(12,5,56,7,'B');c.rect(18,17,14,15,'C');c.rect(22,18,6,6,'E');c.rect(20,24,10,7,'P');c.rect(38,18,23,4,'D');c.rect(38,25,18,2,'N');c.rect(18,36,43,3,'B');c.rect(18,42,10,2,'D');c.rect(32,42,29,2,'N');c.rect(32,46,22,2,'N');c.rect(18,51,10,2,'D');c.rect(32,51,29,2,'N');c.rect(32,55,18,2,'N');c.rect(18,60,43,3,'G');c.rect(18,67,35,2,'N');y=14+round(49*t);c.rect(64,y,2,7,'Y');c.outline();return c


def frame_application(f,n):
    c=Canvas();t=f/n
    # A formal application form contains personal details, selected fields and a signature.
    c.rect(9,6,62,68,'W');c.rect(9,6,62,8,'P');c.rect(15,18,18,3,'D');c.rect(36,16,29,7,'N');c.rect(15,28,18,3,'D');c.rect(36,26,29,7,'N');c.rect(15,38,7,7,'N');c.rect(27,39,31,3,'D');c.rect(15,49,7,7,'N');c.rect(27,50,24,3,'D');c.rect(15,65,46,1,'N')
    if t>.2:line(c,[(16,41),(18,43),(22,37)],'G',2)
    if t>.45:line(c,[(37,20),(55,20)],'B',2)
    if t>.65:line(c,[(37,30),(59,30)],'B',2)
    if t>.8:line(c,[(20,64),(25,59),(29,65),(37,60),(46,63)],'D',2)
    c.outline();return c


def frame_apply(f,n):
    c=Canvas();t=f/n
    # A completed application moves into an employer's submission tray.
    c.rect(8,9,31,39,'W');c.rect(8,9,31,6,'B');c.rect(13,20,20,2,'N');c.rect(13,25,20,2,'N');c.rect(13,30,15,2,'N');line(c,[(13,39),(19,35),(23,40),(31,36)],'D',1);c.rect(44,8,28,37,'N');c.rect(48,12,7,8,'C');c.rect(60,12,7,8,'C');c.rect(48,24,7,8,'C');c.rect(60,24,7,8,'C');c.rect(54,34,8,11,'D');c.rect(34,60,40,12,'B');c.rect(37,54,34,8,'D');u=min(1,t*1.35);x=12+round(30*u);y=44+round(8*u);c.rect(x,y,25,14,'Y');line(c,[(x,y),(x+12,y+7),(x+24,y)],'O',2);c.rect(34,63,40,9,'B');c.outline();return c


def frame_contract(f,n):
    c=Canvas();t=f/n
    # A formal agreement bears two distinct signatures and a seal.
    c.rect(8,6,64,68,'W');c.rect(14,12,52,5,'D')
    for i in range(5):c.rect(14,22+i*5,50-(i%3)*6,2,'N')
    c.rect(14,57,22,1,'N');c.rect(44,57,22,1,'N');line(c,[(16,55),(20,49),(25,56),(34,51)],'B',2)
    if t>.3:line(c,[(46,55),(49,51),(54,55),(62,49)],'D',2)
    if t>.6:poly(c,[(35,60),(44,60),(48,65),(44,71),(35,71),(31,65)],'R');c.rect(37,63,5,5,'Y')
    c.outline();return c


def frame_sign(f,n):
    c=Canvas();t=f/n
    # A pen traces an individual handwritten signature along a document's signature line.
    c.rect(7,8,66,64,'W');c.rect(14,14,45,4,'D')
    for i in range(4):c.rect(14,24+i*6,48-(i%2)*8,2,'N')
    c.rect(13,62,52,1,'N');pts=[(16,60),(21,48),(25,59),(31,52),(35,58),(43,49),(49,57),(57,54)];k=min(len(pts)-1,int(t*len(pts)));x,y=pts[k]
    if k>0:line(c,pts[:k+1],'B',2)
    line(c,[(x,y),(x+13,y-22)],'D',5);line(c,[(x+3,y-5),(x+10,y-17)],'B',3);c.outline();return c


def frame_deadline(f,n):
    c=Canvas();t=f/n
    # A calendar marks a fixed due date while preceding days are crossed off.
    c.rect(7,7,66,66,'W');c.rect(7,7,66,11,'R');c.rect(19,5,5,9,'D');c.rect(56,5,5,9,'D');k=min(5,int(t*6))
    for i in range(6):
        x=12+(i%3)*19;y=24+(i//3)*21;c.rect(x,y,17,18,'Y' if i==5 else 'N');v=10+i;digit(c,x+3,y+4,v//10,'D',1);digit(c,x+9,y+4,v%10,'D',1)
        if i<k and i<5:line(c,[(x+2,y+2),(x+14,y+15)],'R',2);line(c,[(x+14,y+2),(x+2,y+15)],'R',2)
    c.rect(50,65,17,5,'R');c.outline();return c


def frame_qualification(f,n):
    c=Canvas();t=f/n
    # A completed diploma with an official seal represents a formal qualification.
    c.rect(7,12,66,47,'L');c.rect(10,15,60,41,'Y');c.rect(13,18,54,35,'W');c.rect(21,23,38,4,'D');c.rect(20,32,40,2,'N');c.rect(23,38,34,2,'N');line(c,[(20,47),(25,42),(29,48),(37,44)],'B',2);d=round(2*sin(t*2*pi));poly(c,[(49,47),(56,48),(55,69+d),(50,65+d),(45,70+d)],'R');poly(c,[(47,43),(56,40),(62,46),(60,55),(50,58),(44,51)],'Y');c.rect(50,46,6,6,'O');c.outline();return c


def frame_qualify(f,n):
    c=Canvas();t=f/n
    # A learner passes the required assessments and receives a certificate.
    c.rect(7,7,29,45,'W');c.rect(7,7,29,6,'B');k=min(3,int(t*4))
    for i in range(3):
        y=19+i*11;c.rect(11,y,7,7,'N');c.rect(22,y+2,10,2,'D')
        if i<k:line(c,[(12,y+3),(15,y+6),(19,y-1)],'G',2)
    c.rect(45,12,27,34,'L');c.rect(49,17,19,3,'D');c.rect(49,24,19,2,'N');c.rect(49,29,16,2,'N');c.rect(58,35,7,7,'Y');c.rect(33,53,14,13,'E');c.rect(33,53,14,4,'H');c.rect(29,66,22,8,'B')
    if k==3:poly(c,[(37,32),(43,32),(43,27),(49,35),(43,43),(43,38),(37,38)],'G');line(c,[(49,67),(57,59),(58,45)],'E',4)
    c.outline();return c

WORK_APPLICATION={
 'cv':(frame_cv,'A curriculum vitae contains a personal profile, employment history and qualifications.'),
 'application':(frame_application,'A formal application form is progressively completed.'),
 'apply':(frame_apply,'A completed application is submitted to an employer.'),
 'contract':(frame_contract,'A formal agreement receives two signatures and a seal.'),
 'sign':(frame_sign,'A pen writes a signature on a document.'),
 'deadline':(frame_deadline,'A fixed due date approaches as preceding calendar days are crossed off.'),
 'qualification':(frame_qualification,'A completed diploma represents a formal qualification.'),
 'qualify':(frame_qualify,'Passing required assessments leads to receipt of a certificate.'),
}
