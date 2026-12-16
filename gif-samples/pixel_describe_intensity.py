"""Word-specific illustrations of intensity and magnitude. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_loud(f,n):
    c=Canvas();t=f/n
    # A loudspeaker emits large expanding sound waves.
    poly(c,[(5,28),(22,28),(42,12),(42,68),(22,52),(5,52)],'B')
    c.rect(8,32,12,16,'b');c.rect(36,15,6,50,'C')
    for i in range(3):
        x=48+i*10+round(2*sin(t*2*pi-i));r=9+i*9
        line(c,[(x,40-r),(x+5,40-r//2),(x+6,40),(x+5,40+r//2),(x,40+r)],'O',3)
    c.outline();return c


def frame_heavily(f,n):
    c=Canvas();t=f/n
    # Heavy rainfall creates large splashes and fills a puddle.
    poly(c,[(8,20),(11,12),(23,10),(29,4),(43,4),(51,11),(64,12),(72,20),(67,29),(13,29)],'D')
    c.rect(20,13,35,6,'n')
    for i in range(11):
        x=8+(i*19)%65;y=31+int((t*42+i*9)%33)
        line(c,[(x,y),(x-4,y+9)],'B',3)
    poly(c,[(5,72),(17,65),(38,64),(64,65),(75,72),(64,76),(17,76)],'C')
    d=round(3*sin(t*4*pi));line(c,[(23,69),(17,60+d)],'B',2);line(c,[(50,69),(58,59-d)],'B',2)
    c.outline();return c


def frame_extreme(f,n):
    c=Canvas();t=f/n
    # A thermometer reaches the upper extreme of its measurement scale.
    poly(c,[(20,8),(31,8),(35,13),(35,54),(42,61),(42,69),(35,76),(16,76),(9,69),(9,61),(16,54),(16,13)],'W')
    c.rect(21,14,9,47,'N');c.rect(17,58,18,14,'R')
    h=20+round(27*min(1,t*1.7));c.rect(23,61-h,5,h,'R')
    for y in range(12,55,8):c.rect(38,y,7,2,'D')
    c.rect(49,9,22,10,'R');c.rect(49,19,22,10,'O');c.rect(49,29,22,10,'Y');c.rect(49,39,22,10,'G');c.rect(49,49,22,10,'B')
    y=42-round(28*min(1,t*1.7));poly(c,[(47,y),(40,y+5),(47,y+10)],'K')
    c.outline();return c


def frame_extremely(f,n):
    c=Canvas();t=f/n
    # An unusually strong wind bends a tree almost horizontal.
    c.rect(5,70,70,5,'G');d=round(4*sin(t*2*pi))
    line(c,[(24,70),(23,53),(29,36),(43+d,23),(59+d,21)],'H',8)
    for x,y in [(39,17),(50,10),(62,14),(65,25),(48,27)]:
        poly(c,[(x-10+d,y),(x-7+d,y-7),(x+7+d,y-8),(x+12+d,y),(x+7+d,y+8),(x-7+d,y+7)],'G')
    for i in range(3):
        x=3+round(17*t);y=10+i*18;line(c,[(x,y),(x+18,y),(x+26,y-3)],'C',3)
    c.outline();return c


def frame_huge(f,n):
    c=Canvas();t=f/n
    # A huge blue whale dominates a small sailing boat.
    c.rect(3,31,74,4,'C')
    poly(c,[(7,49),(13,39),(31,35),(53,38),(65,47),(73,42),(76,51),(68,57),(54,65),(27,68),(14,63),(6,57)],'B')
    poly(c,[(12,57),(24,63),(43,64),(55,60),(50,68),(24,70)],'W')
    c.rect(14,47,5,4,'K');poly(c,[(36,57),(44,61),(30,70),(26,65)],'b')
    d=round(2*sin(t*2*pi));line(c,[(23,36),(23,26+d),(17,20+d)],'C',3);line(c,[(23,27+d),(30,21+d)],'C',3)
    poly(c,[(51,26),(75,26),(70,31),(56,31)],'T');c.rect(62,8,2,18,'D');poly(c,[(60,10),(60,24),(49,24)],'W')
    c.outline();return c


def frame_little(f,n):
    c=Canvas();t=f/n
    # A tiny teacup is shown against a full-size mug of identical proportions.
    c.rect(7,15,36,47,'B');c.rect(10,18,30,7,'b');c.rect(7,57,36,5,'b')
    line(c,[(43,26),(52,26),(55,34),(55,43),(48,48),(43,48)],'B',5)
    c.rect(60,49,12,15,'Y');c.rect(60,49,12,3,'y');line(c,[(72,52),(76,52),(76,59),(72,59)],'Y',2)
    d=round(2*sin(t*2*pi));line(c,[(58,37+d),(65,45+d),(72,37+d)],'O',3)
    c.rect(4,65,73,4,'T');c.outline();return c


def frame_light(f,n):
    c=Canvas();t=f/n
    # A light bulb switches on and illuminates its surroundings.
    on=t>.22
    poly(c,[(25,11),(34,6),(46,6),(55,11),(61,22),(59,34),(48,47),(48,58),(32,58),(32,47),(21,34),(19,22)],'Y' if on else 'N')
    line(c,[(34,46),(34,32),(40,38),(46,32),(46,46)],'O' if on else 'D',2)
    c.rect(31,58,18,12,'n');c.rect(34,70,12,5,'D')
    for y in (60,65):c.rect(31,y,18,2,'W')
    if on:
        for a in range(0,360,45):
            angle=a*pi/180;x=40+round(29*cos(angle));y=26+round(25*sin(angle));xx=40+round(36*cos(angle));yy=26+round(30*sin(angle))
            if 2<yy<53:line(c,[(x,y),(xx,yy)],'O',3)
    c.outline();return c

INTENSITY={
 'loud':(frame_loud,'Large sound waves expand outward from a loudspeaker.'),
 'heavily':(frame_heavily,'Intense rainfall produces frequent large drops and splashes.'),
 'extreme':(frame_extreme,'A thermometer reaches the upper extreme of its scale.'),
 'extremely':(frame_extremely,'Exceptionally strong wind bends a tree dramatically.'),
 'huge':(frame_huge,'A blue whale dwarfs a small sailing boat.'),
 'little':(frame_little,'A tiny cup is contrasted with an ordinary large mug.'),
 'light':(frame_light,'A light bulb illuminates and casts rays of light.'),
}
