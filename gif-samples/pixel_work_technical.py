"""Individually authored technical and transport professions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_architect(f,n):
    c=Canvas();t=f/n
    # An architect works on a floor plan beside a small architectural model.
    c.rect(8,9,15,16,'E');c.rect(8,9,15,5,'h');c.rect(6,25,20,24,'B');c.rect(6,49,68,24,'T');c.rect(12,46,38,23,'W');line(c,[(16,50),(45,50),(45,65),(16,65),(16,50),(29,50),(29,58),(39,58),(39,65)],'B',2);line(c,[(16,58),(24,58)],'B',2);d=round(8*sin(t*2*pi));line(c,[(24,30),(32,42),(32+d,54)],'E',4);line(c,[(31+d,60),(37+d,49)],'D',2);c.rect(52,30,18,18,'N');poly(c,[(49,30),(61,18),(73,30)],'R');c.rect(55,34,5,6,'C');c.rect(63,36,5,12,'H');c.rect(49,48,24,4,'L');c.outline();return c


def frame_engineer(f,n):
    c=Canvas();t=f/n
    # An engineer checks the fit of a mechanical component against a drawing.
    c.rect(10,12,16,16,'S');poly(c,[(7,17),(10,8),(25,8),(30,17)],'Y');c.rect(7,17,23,3,'O');c.rect(7,28,23,23,'B');c.rect(7,32,23,4,'Y');c.rect(5,51,70,23,'T');c.rect(9,54,30,16,'W');line(c,[(13,58),(30,58),(30,65),(13,65),(13,58)],'B',1);c.rect(49,31,21,24,'N');c.rect(53,35,13,16,'D');d=round(4*sin(t*2*pi));line(c,[(28,31),(37,39),(46+d,43)],'S',4);line(c,[(43+d,34),(43+d,51),(65,51)],'H',3);c.rect(39+d,33,8,4,'N');c.rect(40+d,49,8,4,'N');c.outline();return c


def frame_engineering(f,n):
    c=Canvas();t=f/n
    # A mechanism links three differently sized rotating gears to a driven shaft.
    for cx,cy,r,col,sgn in ((24,29,17,'B',1),(49,42,12,'Y',-1),(28,61,9,'N',1)):
        pts=[]
        for i in range(48):
            a=i*pi/24+sgn*t*2*pi*(17/r);rr=r+(2 if i%4 in (1,2) else -2);pts.append((cx+round(rr*cos(a)),cy+round(rr*sin(a))))
        poly(c,pts,col);poly(c,[(cx+round(5*cos(a*pi/12)),cy+round(5*sin(a*pi/12))) for a in range(24)],'D');a=sgn*t*2*pi;line(c,[(cx,cy),(cx+round((r-5)*cos(a)),cy+round((r-5)*sin(a)))],'W',2)
    c.rect(61,38,12,8,'N');c.rect(64,46,6,23,'D');c.rect(58,69,18,4,'H');c.outline();return c


def frame_chef(f,n):
    c=Canvas();t=f/n
    # A chef in a tall white hat stirs a saucepan on a professional kitchen stove.
    c.rect(15,22,18,17,'E');c.rect(16,12,16,12,'W');c.rect(10,7,10,12,'W');c.rect(20,5,10,14,'W');c.rect(30,8,8,12,'W');c.rect(13,19,23,5,'N');c.rect(12,39,26,23,'W');c.rect(24,41,3,18,'N');c.rect(29,46,3,3,'D');c.rect(29,53,3,3,'D');c.rect(5,63,70,11,'D');c.rect(40,47,30,16,'N');c.rect(36,47,38,4,'D');c.rect(49,44,12,4,'H');d=round(5*sin(t*2*pi));line(c,[(36,42),(45,37),(51+d,42)],'E',5);line(c,[(51+d,42),(56,55)],'H',3)
    for i in range(2):x=47+i*15;y=30-round(9*t);line(c,[(x,y+8),(x+3,y+4),(x,y)],'C',2)
    c.outline();return c


def frame_pilot(f,n):
    c=Canvas();t=f/n
    # A uniformed pilot sits behind aircraft controls and a cockpit windshield.
    c.rect(5,5,70,69,'N');c.rect(9,9,62,34,'C');c.rect(38,9,4,34,'D');c.rect(9,36,62,7,'W');c.rect(9,38,62,5,'B');x=15+round(19*t);c.rect(x,17,18,5,'W');c.rect(x+4,13,9,5,'W');c.rect(29,24,22,20,'S');c.rect(26,21,28,7,'D');c.rect(32,15,16,8,'D');c.rect(37,18,6,3,'Y');c.rect(26,44,28,20,'D');c.rect(26,46,7,4,'Y');c.rect(47,46,7,4,'Y');c.rect(36,44,8,16,'W');c.rect(39,46,3,13,'B');c.rect(6,63,68,10,'D');c.rect(11,65,13,6,'G');c.rect(29,65,10,6,'B');c.rect(44,65,10,6,'Y');c.rect(59,65,11,6,'C');d=round(2*sin(t*2*pi));line(c,[(28,49),(21,59),(34+d,64)],'S',4);line(c,[(52,49),(59,59),(46+d,64)],'S',4);c.outline();return c


def frame_sailor(f,n):
    c=Canvas();t=f/n
    # A sailor handles a rope aboard a moving ship.
    c.rect(5,5,70,69,'C');c.rect(5,56,70,18,'B');poly(c,[(7,50),(73,50),(65,68),(17,68)],'T');c.rect(15,37,2,13,'N');c.rect(66,37,2,13,'N');line(c,[(15,37),(68,37)],'N',2);c.rect(33,14,14,15,'E');c.rect(29,11,22,6,'W');c.rect(35,7,10,5,'W');c.rect(30,29,21,17,'W');c.rect(30,34,21,4,'B');c.rect(30,41,21,4,'B');c.rect(32,46,8,6,'D');c.rect(43,46,8,6,'D');d=round(4*sin(t*2*pi));line(c,[(31,31),(23,39),(18,28+d)],'E',4);line(c,[(50,31),(58,39),(62,28-d)],'E',4);line(c,[(18,11),(18,28+d),(40,47),(62,28-d),(62,11)],'H',2);c.outline();return c


def frame_captain(f,n):
    c=Canvas();t=f/n
    # A ship captain steers at the helm wearing a peaked cap and rank stripes.
    c.rect(6,6,68,68,'L');c.rect(10,9,60,26,'C');c.rect(38,9,3,26,'N');c.rect(10,27,60,8,'B');c.rect(28,16,24,20,'E');c.rect(25,12,30,7,'D');c.rect(31,7,18,7,'W');c.rect(37,13,6,4,'Y');c.rect(25,36,30,29,'D');c.rect(26,38,8,5,'Y');c.rect(47,38,8,5,'Y');c.rect(36,36,8,18,'W');c.rect(39,38,3,13,'B');cx=40;cy=55;r=15;line(c,[(cx+round(r*cos(a*pi/24)),cy+round(r*sin(a*pi/24))) for a in range(49)],'H',4)
    for i in range(6):a=i*pi/3+t*pi/3;line(c,[(cx,cy),(cx+round(19*cos(a)),cy+round(19*sin(a)))],'T',3)
    c.rect(37,52,7,7,'Y');line(c,[(26,43),(22,49),(26,54)],'E',4);line(c,[(54,43),(58,49),(54,54)],'E',4);c.outline();return c


def frame_equipment(f,n):
    c=Canvas();t=f/n
    # A tool case opens to reveal several distinct pieces of working equipment.
    c.rect(6,27,68,46,'D');c.rect(10,31,60,38,'N');c.rect(29,21,22,6,'D');c.rect(34,17,12,5,'N');c.rect(12,35,56,30,'L');line(c,[(20,41),(20,61)],'H',4);c.rect(12,36,17,8,'N');line(c,[(34,58),(45,39)],'D',4);poly(c,[(41,36),(47,34),(51,39),(46,44)],'N');c.rect(51,48,13,13,'Y');c.rect(55,51,6,6,'D');d=round(5*sin(t*pi));c.rect(51,57,13+d,3,'T');c.outline();return c

WORK_TECHNICAL={
 'architect':(frame_architect,'An architect works on a floor plan beside a model house.'),
 'engineer':(frame_engineer,'An engineer wearing safety equipment checks a mechanical component against its drawing.'),
 'engineering':(frame_engineering,'Interconnected rotating gears illustrate the design of mechanical systems.'),
 'chef':(frame_chef,'A chef wearing a professional cooking uniform stirs a saucepan.'),
 'pilot':(frame_pilot,'A uniformed pilot sits at aircraft cockpit controls.'),
 'sailor':(frame_sailor,'A sailor handles a rope aboard a ship.'),
 'captain':(frame_captain,'A ship captain wearing rank insignia steers at the helm.'),
 'equipment':(frame_equipment,'A working tool case contains several different pieces of equipment.'),
}
