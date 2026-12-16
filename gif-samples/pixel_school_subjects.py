"""Individually authored school subject animations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_maths(f,n):
    c=Canvas();t=f/n
    # Arithmetic and geometry occupy separate areas of a mathematics exercise.
    c.rect(5,6,70,68,'B');c.rect(9,10,62,60,'W')
    line(c,[(15,19),(25,19),(25,25),(15,25),(15,32),(25,32)],'D',3)
    c.rect(31,24,11,3,'D');c.rect(35,20,3,11,'D')
    line(c,[(48,19),(58,19),(58,32),(48,32),(58,26),(48,26)],'D',3)
    c.rect(17,39,12,3,'D');c.rect(17,45,12,3,'D')
    if t>.35:line(c,[(38,37),(50,37),(38,37),(38,44),(50,44),(50,51),(38,51)],'G',3)
    line(c,[(15,64),(15,53),(30,64),(15,64)],'B',2);line(c,[(54,64),(54,53),(67,53),(67,64),(54,64)],'P',2)
    c.outline();return c


def frame_biology(f,n):
    c=Canvas();t=f/n
    # A microscope reveals a living cell with a nucleus and internal structures.
    c.rect(8,68,31,6,'D');line(c,[(18,66),(18,50),(28,38),(28,25)],'N',7)
    poly(c,[(15,11),(26,7),(43,27),(32,34)],'B');line(c,[(31,31),(38,39)],'D',6);c.rect(8,43,33,5,'D');c.rect(17,39,17,4,'C')
    x,y=54,43;d=round(2*sin(t*2*pi));poly(c,[(x+round((21+d)*cos(i*pi/12)),y+round(24*sin(i*pi/12))) for i in range(24)],'G')
    poly(c,[(x+round(17*cos(i*pi/12)),y+round(20*sin(i*pi/12))) for i in range(24)],'L')
    poly(c,[(x+round(8*cos(i*pi/8)),y+round(9*sin(i*pi/8))) for i in range(16)],'P');c.rect(x-2,y-2,5,5,'p')
    for i,(dx,dy) in enumerate(((-9,-12),(10,-10),(-12,10),(10,13))):c.rect(x+dx,y+dy+round(2*sin(t*2*pi+i)),5,4,'O')
    c.outline();return c


def frame_chemistry(f,n):
    c=Canvas();t=f/n
    # Two reagents mix in a flask and visibly change colour.
    poly(c,[(28,21),(43,21),(43,36),(60,62),(54,73),(17,73),(11,62),(28,36)],'C')
    col='G' if t>.45 else 'B';poly(c,[(20,50),(51,50),(57,62),(51,69),(21,69),(15,62)],col)
    c.rect(25,19,21,5,'N');c.rect(32,25,4,14,'W')
    d=round(5*sin(t*2*pi));poly(c,[(49,6),(71,11),(66,30),(57,37),(47,30)],'N');poly(c,[(49,19),(68,22),(64,30),(57,33),(50,29)],'Y')
    if .2<t<.7:line(c,[(51,31),(43,41+d),(36,48)],'Y',3)
    if t>.45:
        for i in range(4):c.rect(24+i*7,61-int((t*28+i*5)%21),4,4,'W')
    c.outline();return c


def frame_physics(f,n):
    c=Canvas();t=f/n
    # A pendulum demonstrates gravity and periodic motion beside a simple force diagram.
    c.rect(5,6,70,6,'T');c.rect(33,12,14,4,'D');a=.65*sin(t*2*pi);x=40+round(40*sin(a));y=15+round(40*cos(a))
    line(c,[(40,16),(x,y)],'D',2);poly(c,[(x+round(9*cos(i*pi/8)),y+round(9*sin(i*pi/8))) for i in range(16)],'N');c.rect(x-3,y-4,5,4,'W')
    line(c,[(40,18),(40,62)],'N',1);line(c,[(15,69),(40,73),(65,69)],'B',2)
    line(c,[(x,y+11),(x,y+18)],'O',2);poly(c,[(x-5,y+15),(x+5,y+15),(x,y+22)],'O')
    c.outline();return c


def frame_geography(f,n):
    c=Canvas();t=f/n
    # A globe rotates over a folded topographic map.
    c.rect(37,52,5,13,'D');c.rect(25,65,29,6,'N');line(c,[(40,8),(63,16),(70,31),(65,48),(43,59)],'D',3)
    x,y=38,32;r=25;poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],'B')
    d=round(6*sin(t*2*pi));poly(c,[(20+d,15),(34+d,12),(45+d,21),(40+d,31),(29+d,32),(26+d,43),(19+d,34)],'G');poly(c,[(46+d,36),(56+d,33),(57+d,45),(48+d,53),(42+d,48)],'G')
    line(c,[(15,32),(61,32)],'C',1);line(c,[(38,8),(32,18),(29,32),(32,46),(38,56)],'C',1);line(c,[(38,8),(45,18),(48,32),(45,46),(38,56)],'C',1)
    poly(c,[(5,58),(14,54),(25,58),(34,54),(34,73),(25,77),(14,73),(5,77)],'W');line(c,[(8,70),(16,60),(24,68),(31,58)],'G',2)
    c.outline();return c


def frame_history(f,n):
    c=Canvas();t=f/n
    # A historical timeline progresses from ancient architecture to later inventions.
    poly(c,[(4,27),(17,7),(31,27)],'T');c.rect(12,27,11,5,'H')
    c.rect(33,14,16,19,'N');c.rect(30,10,7,9,'N');c.rect(45,10,7,9,'N');c.rect(40,23,5,10,'D')
    c.rect(58,21,15,12,'D');c.rect(62,11,5,10,'H');c.rect(55,16,7,5,'N');c.rect(58,31,6,6,'K');c.rect(69,31,6,6,'K')
    line(c,[(8,46),(71,46)],'D',3)
    for x in (17,41,65):c.rect(x-2,41,5,10,'D');line(c,[(x,51),(x,58)],'N',2)
    x=9+round(60*t);poly(c,[(x-4,61),(x+4,61),(x+4,66),(x+8,66),(x,74),(x-8,66),(x-4,66)],'O')
    c.outline();return c


def frame_literature(f,n):
    c=Canvas();t=f/n
    # A book of imaginative writing contains a story illustration and carefully arranged text.
    poly(c,[(5,14),(39,20),(75,14),(75,68),(40,75),(5,68)],'W');line(c,[(40,20),(40,75)],'N',2)
    c.rect(10,22,24,22,'C');c.rect(10,37,24,7,'G');c.rect(17,29,11,13,'T');c.rect(15,26,6,7,'N');c.rect(25,26,6,7,'N');c.rect(21,36,4,6,'D')
    for y in (50,56,62):c.rect(10,y,23,2,'D')
    for y in range(25,65,6):c.rect(46,y,22-(y%3)*3,2,'D')
    d=round(3*sin(t*2*pi));poly(c,[(52,12+d),(65,12+d),(65,26+d),(58,22+d),(52,26+d)],'R')
    c.outline();return c


def frame_art(f,n):
    c=Canvas();t=f/n
    # A palette, brushes and a framed abstract composition represent visual art.
    c.rect(25,5,48,48,'T');c.rect(29,9,40,40,'W');poly(c,[(33,14),(48,14),(42,34),(33,29)],'B');poly(c,[(50,17),(64,12),(64,32),(51,38)],'R');poly(c,[(34,43),(50,31),(65,43)],'Y')
    poly(c,[(6,39),(19,34),(37,38),(46,50),(42,66),(28,74),(10,69),(4,55)],'T');c.rect(13,44,8,7,'R');c.rect(26,42,8,7,'B');c.rect(33,52,8,7,'G');c.rect(22,61,8,7,'Y');c.rect(10,56,7,7,'P');c.rect(22,52,6,5,'H')
    d=round(3*sin(t*2*pi));line(c,[(51,73),(62+d,47)],'H',4);line(c,[(60+d,50),(65+d,40)],'N',5);c.rect(63+d,37,5,7,'R')
    c.outline();return c

SCHOOL_SUBJECTS={
 'maths':(frame_maths,'A mathematics exercise combines arithmetic and geometric figures.'),
 'biology':(frame_biology,'A microscope reveals the structures of a living cell.'),
 'chemistry':(frame_chemistry,'Two reagents mix in a flask and produce a colour-changing reaction.'),
 'physics':(frame_physics,'A swinging pendulum illustrates gravity and periodic motion.'),
 'geography':(frame_geography,'A rotating globe and a folded topographic map represent geography.'),
 'history':(frame_history,'A timeline progresses from ancient architecture through later inventions.'),
 'literature':(frame_literature,'An illustrated story and written passages represent imaginative literature.'),
 'art':(frame_art,'A palette, brushes and a framed abstract composition represent visual art.'),
}
