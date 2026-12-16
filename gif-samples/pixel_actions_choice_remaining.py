"""Individual decision-making and selection actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_decide(f,n):
    c=Canvas();t=f/n
    # A person considers two alternatives and makes a definite choice.
    c.rect(27,42,26,24,'S');c.rect(27,42,26,6,'H');c.rect(32,53,4,4,'K');c.rect(44,53,4,4,'K');poly(c,[(28,66),(52,66),(61,75),(19,75)],'B')
    c.rect(7,8,28,28,'N');c.rect(10,11,22,22,'W');c.rect(45,8,28,28,'N');c.rect(48,11,22,22,'W');c.rect(16,16,10,12,'G');poly(c,[(51,25),(59,15),(67,25),(67,29),(51,29)],'P')
    if t<.5:
        d=round(2*sin(t*4*pi));line(c,[(37,15+d),(40,12+d),(43,15+d),(43,20+d),(40,24+d)],'D',2);c.rect(39,27+d,3,3,'D')
    else:
        line(c,[(44,42),(54,33)],'O',3);line(c,[(52,20),(57,26),(67,15)],'G',3)
    c.outline();return c


def frame_prefer(f,n):
    c=Canvas();t=f/n
    # Two available drinks remain visible, with a heart above the preferred one.
    for x,col in ((9,'B'),(44,'O')):
        poly(c,[(x,34),(x+25,34),(x+21,66),(x+4,66)],col);line(c,[(x+25,41),(x+31,41),(x+31,53),(x+24,53)],col,3);c.rect(x+4,36,17,4,'L')
    d=round(2*sin(t*2*pi));poly(c,[(56,12-d),(49,7-d),(43,12-d),(43,18-d),(56,30+d),(69,18-d),(69,12-d),(63,7-d)],'R');line(c,[(48,12-d),(51,10-d)],'M',2);c.outline();return c


def frame_pick(f,n):
    c=Canvas();t=f/n
    # A hand picks a ripe apple from a branch.
    line(c,[(5,14),(33,20),(74,12)],'H',7);poly(c,[(17,16),(15,5),(30,8),(33,17)],'G');poly(c,[(53,16),(60,4),(73,6),(68,17)],'G')
    for x in (18,61):line(c,[(x,17),(x,30)],'H',2);poly(c,[(x-9,31),(x-4,27),(x+5,27),(x+10,31),(x+8,43),(x,48),(x-8,43)],'R')
    d=round(22*min(1,max(0,t-.3)*2));line(c,[(39,19),(39,29)],'H',2) if d==0 else None;poly(c,[(30,30+d),(35,26+d),(44,26+d),(49,30+d),(47,42+d),(39,47+d),(31,42+d)],'R');line(c,[(39,27+d),(40,22+d)],'H',2)
    poly(c,[(35,47+d),(27,43+d),(23,34+d),(27,31+d),(32,38+d),(46,42+d),(50,49+d),(46,57+d),(33,56+d)],'S');c.outline();return c


def frame_avoid(f,n):
    c=Canvas();t=f/n
    # A moving person deliberately follows a curved route around an obstacle.
    c.rect(5,5,70,70,'T');poly(c,[(30,34),(38,26),(52,28),(58,41),(50,51),(33,50),(26,43)],'N');poly(c,[(30,34),(38,26),(52,28),(47,37),(34,39)],'W');pts=[(40+round(27*cos(pi*.5+i*pi/32)),40+round(29*sin(pi*.5+i*pi/32))) for i in range(33)];line(c,pts,'W',3);u=min(1,t*1.3);a=pi*.5+u*pi;x=40+round(27*cos(a));y=40+round(29*sin(a));c.rect(x-5,y-7,11,10,'S');c.rect(x-5,y-7,11,3,'H');c.rect(x-6,y+3,13,9,'B');c.rect(x-5,y+12,4,5,'D');c.rect(x+2,y+12,4,5,'D');c.outline();return c


def frame_focus(f,n):
    c=Canvas();t=f/n
    # Attention narrows onto a single central object while distractions recede.
    for x,y,col in ((13,15,'N'),(64,15,'N'),(13,64,'N'),(64,64,'N')):c.rect(x-7,y-7,14,14,col);c.rect(x-4,y-4,8,8,'W')
    poly(c,[(40,22),(55,32),(55,50),(40,60),(25,50),(25,32)],'Y');c.rect(35,35,10,12,'O');r=29-round(11*min(1,t*1.5))
    for sx in (-1,1):
        for sy in (-1,1):
            x=40+sx*r;y=41+sy*r;line(c,[(x-sx*8,y),(x,y),(x,y-sy*8)],'B',3)
    c.outline();return c


def frame_identify(f,n):
    c=Canvas();t=f/n
    # A specimen is matched to its corresponding identification card.
    poly(c,[(8,40),(12,23),(24,17),(34,23),(31,40),(20,48),(10,46)],'G');line(c,[(12,49),(28,25)],'g',2);c.rect(44,8,29,60,'N');c.rect(47,11,23,54,'W');poly(c,[(50,31),(52,20),(60,16),(67,21),(65,31),(58,38),(51,36)],'G');line(c,[(51,39),(64,22)],'g',1);c.rect(50,45,17,3,'D');c.rect(50,51,13,2,'N')
    d=round(3*sin(t*pi));line(c,[(32+d,43),(44+d,43)],'O',3);poly(c,[(41+d,38),(49+d,43),(41+d,48)],'O')
    if t>.55:line(c,[(49,58),(54,63),(64,54)],'G',3)
    c.outline();return c


def frame_locate(f,n):
    c=Canvas();t=f/n
    # A moving search marker finds a specific house on a street map.
    c.rect(5,5,70,70,'G');c.rect(29,5,9,70,'T');c.rect(5,33,70,9,'T');c.rect(55,5,6,70,'T');c.rect(5,59,70,6,'T')
    for x,y in ((10,11),(42,11),(10,45),(42,45),(64,46)):c.rect(x,y+5,8,9,'L');poly(c,[(x-2,y+5),(x+4,y),(x+10,y+5)],'R')
    u=min(1,t*1.5);x=round(15+31*u);y=round(57-35*u);poly(c,[(x-7,y-11),(x+7,y-11),(x+11,y-5),(x+10,y+2),(x,y+13),(x-10,y+2),(x-11,y-5)],'B');c.rect(x-4,y-7,8,8,'W');c.outline();return c


def frame_notice(f,n):
    c=Canvas();t=f/n
    # A person's attention suddenly shifts toward a previously unnoticed object.
    c.rect(10,16,29,33,'E');c.rect(10,16,29,7,'h');d=0 if t<.4 else 4;c.rect(15+d,29,6,5,'K');c.rect(28+d,29,6,5,'K');line(c,[(19,42),(28,42)],'K',2);poly(c,[(15,49),(34,49),(44,59),(44,74),(5,74),(5,59)],'P');poly(c,[(57,43),(68,43),(74,50),(70,63),(55,63),(50,52)],'Y');c.rect(58,38,7,5,'H')
    if t>.4:
        line(c,[(43,32),(53,44)],'N',1);line(c,[(61,12),(61,26)],'O',4);c.rect(59,30,5,5,'O')
    c.outline();return c

ACTIONS_CHOICE_REMAINING={
 'decide':(frame_decide,'A person considers two alternatives before selecting one.'),
 'prefer':(frame_prefer,'A heart indicates a preference between two available drinks.'),
 'pick':(frame_pick,'A hand removes one ripe apple from a branch.'),
 'avoid':(frame_avoid,'A person deliberately follows a route around an obstacle.'),
 'focus':(frame_focus,'Attention narrows onto a central object among distractions.'),
 'identify':(frame_identify,'A leaf specimen is matched to its identification card.'),
 'locate':(frame_locate,'A search marker finds a particular house on a street map.'),
 'notice':(frame_notice,'A person suddenly notices a previously overlooked object.'),
}
