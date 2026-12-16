"""Individually authored ceremonial, fictional and public roles. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_king(f,n):
    c=Canvas();t=f/n
    # A crowned monarch sits on a throne holding a sceptre.
    c.rect(10,14,54,57,'T');c.rect(15,18,44,48,'r');c.rect(6,54,14,17,'H');c.rect(55,54,13,17,'H')
    poly(c,[(23,19),(45,19),(52,27),(52,42),(44,48),(24,48),(17,42),(17,27)],'E')
    poly(c,[(19,22),(17,5),(27,12),(34,3),(41,12),(51,5),(49,22)],'Y');c.rect(21,19,26,4,'y');c.rect(32,13,5,5,'R')
    c.rect(25,33,4,4,'K');c.rect(40,33,4,4,'K');poly(c,[(24,42),(34,45),(45,42),(43,49),(34,53),(26,49)],'H')
    poly(c,[(24,48),(44,48),(55,68),(13,68)],'R');c.rect(28,51,13,17,'W');c.rect(28,57,13,3,'Y')
    line(c,[(65,27),(65,71)],'Y',4);poly(c,[(65,14),(72,20),(72,27),(65,33),(58,27),(58,20)],'Y');c.rect(63,21,5,5,'B')
    d=round(2*sin(t*2*pi));line(c,[(75,10-d),(75,18+d)],'Y',2);line(c,[(71-d,14),(79,14)],'Y',2)
    c.outline();return c


def frame_queen(f,n):
    c=Canvas();t=f/n
    # A queen wearing a jeweled crown and ceremonial robe holds a royal orb.
    poly(c,[(19,19),(48,19),(58,29),(58,48),(49,55),(18,55),(9,45),(9,29)],'H')
    poly(c,[(21,23),(46,23),(50,31),(47,43),(39,50),(28,50),(20,43),(17,31)],'S')
    poly(c,[(17,23),(15,8),(24,13),(29,4),(36,13),(43,4),(49,13),(55,8),(52,23)],'Y');c.rect(19,20,31,4,'y');c.rect(32,14,5,5,'P')
    c.rect(25,33,4,4,'K');c.rect(41,33,4,4,'K');line(c,[(27,43),(34,46),(42,43)],'K',2)
    poly(c,[(21,50),(47,50),(58,73),(8,73)],'P');poly(c,[(24,50),(34,61),(44,50),(48,73),(20,73)],'W');c.rect(31,59,7,5,'Y')
    d=round(2*sin(t*2*pi));x=64;y=52+d
    poly(c,[(x+round(10*cos(i*pi/8)),y+round(10*sin(i*pi/8))) for i in range(16)],'Y');c.rect(x-2,y-10,4,20,'y');c.rect(x-10,y-2,20,4,'y');c.rect(x-2,y-16,4,8,'Y');c.rect(x-5,y-14,10,3,'Y')
    line(c,[(50,58),(55,66),(64,63+d)],'S',5);c.outline();return c


def frame_prince(f,n):
    c=Canvas();t=f/n
    # A young royal wearing a small coronet and a ceremonial sash.
    poly(c,[(23,18),(48,18),(57,26),(57,40),(48,49),(23,49),(14,40),(14,26)],'S');c.rect(18,18,35,6,'H')
    poly(c,[(22,20),(20,8),(29,13),(35,5),(42,13),(51,8),(49,20)],'Y');c.rect(24,18,23,4,'y')
    c.rect(25,32,5,4,'K');c.rect(43,32,5,4,'K');line(c,[(28,42),(36,45),(44,42)],'K',2)
    poly(c,[(23,49),(48,49),(63,60),(59,74),(11,74),(8,60)],'B');poly(c,[(24,49),(36,58),(47,49),(45,63),(26,63)],'W')
    poly(c,[(18,50),(25,49),(58,73),(47,73)],'R');c.rect(45,64,7,7,'Y')
    d=round(2*sin(t*2*pi));line(c,[(63,14-d),(63,26+d)],'Y',2);line(c,[(57-d,20),(69+d,20)],'Y',2)
    c.outline();return c


def frame_princess(f,n):
    c=Canvas();t=f/n
    # A young royal wears a tiara and formal ceremonial clothing.
    poly(c,[(22,15),(49,15),(60,26),(60,47),(53,57),(17,57),(10,46),(10,27)],'h')
    poly(c,[(23,23),(48,23),(53,30),(51,42),(42,49),(30,49),(21,42),(18,30)],'E')
    poly(c,[(19,22),(23,13),(30,17),(36,6),(43,17),(50,13),(54,22)],'N');c.rect(21,21,31,3,'W');c.rect(34,12,5,6,'C')
    c.rect(26,32,4,4,'K');c.rect(42,32,4,4,'K');line(c,[(28,42),(36,45),(44,42)],'K',2)
    poly(c,[(25,49),(46,49),(53,59),(66,74),(6,74),(19,59)],'P');poly(c,[(25,49),(36,59),(46,49),(48,64),(23,64)],'M');c.rect(22,62,27,4,'Y')
    d=round(2*sin(t*2*pi));poly(c,[(64,29-d),(67,36),(74,39),(67,42),(64,49+d),(61,42),(54,39),(61,36)],'Y')
    c.outline();return c


def frame_bride(f,n):
    c=Canvas();t=f/n
    # A bride in wedding attire carries a bouquet beneath a veil.
    poly(c,[(23,8),(48,8),(58,18),(67,59),(13,59),(12,26)],'W')
    poly(c,[(23,12),(47,12),(54,21),(54,35),(46,43),(24,43),(16,35),(16,21)],'S');c.rect(20,12,30,7,'A')
    c.rect(25,26,4,4,'K');c.rect(42,26,4,4,'K');line(c,[(27,35),(35,39),(43,35)],'K',2)
    poly(c,[(24,43),(46,43),(51,56),(65,74),(9,74),(19,56)],'W');poly(c,[(24,43),(35,51),(46,43),(49,56),(21,56)],'C')
    d=round(2*sin(t*2*pi));line(c,[(35,69),(35,50+d)],'G',4)
    for x,y,col in ((26,47,'R'),(36,43,'M'),(46,47,'R'),(31,54,'M'),(41,54,'M')):c.rect(x-4,y-4+d,9,9,col);c.rect(x-1,y-1+d,3,3,'Y')
    line(c,[(20,49),(25,62),(35,63)],'S',5);line(c,[(49,49),(46,62),(35,63)],'S',5)
    c.outline();return c


def frame_celebrity(f,n):
    c=Canvas();t=f/n
    # A public figure poses on a red carpet while camera flashes appear.
    poly(c,[(18,73),(62,73),(52,49),(28,49)],'R')
    poly(c,[(31,7),(48,7),(55,14),(55,28),(48,35),(31,35),(24,28),(24,14)],'E');c.rect(27,7,25,6,'h');c.rect(32,21,4,4,'K');c.rect(45,21,4,4,'K');line(c,[(33,28),(40,31),(47,28)],'K',1)
    poly(c,[(31,35),(48,35),(55,56),(24,56)],'P');line(c,[(30,56),(29,72)],'D',6);line(c,[(49,56),(50,72)],'D',6)
    for i,x in enumerate((5,58)):
        c.rect(x,40,17,12,'D');c.rect(x+4,36,9,5,'N');c.rect(x+5,43,8,7,'B')
        if (f+i*4)%10<3:
            y=26;line(c,[(x+8,y-7),(x+8,y+7)],'Y',3);line(c,[(x+1,y),(x+15,y)],'Y',3)
    c.outline();return c


def frame_hero(f,n):
    c=Canvas();t=f/n
    # A rescuer helps a stranded animal down from a tree; heroism through helping.
    c.rect(57,18,8,55,'H');poly(c,[(40,19),(44,9),(54,4),(68,7),(76,18),(74,31),(60,36),(46,31)],'G')
    c.rect(63,29,11,8,'T');poly(c,[(63,29),(63,22),(68,27),(74,22),(74,29)],'T');c.rect(66,30,2,2,'K');c.rect(71,30,2,2,'K')
    line(c,[(18,73),(51,27)],'N',4);line(c,[(29,73),(62,27)],'N',4)
    for i in range(5):line(c,[(20+i*6,69-i*8),(31+i*6,69-i*8)],'N',2)
    d=round(8*min(1,t*1.7));x=35+d;y=35-d
    c.rect(x-6,y,13,13,'S');c.rect(x-7,y-3,15,5,'Y');c.rect(x-7,y+13,15,19,'O');c.rect(x-7,y+18,15,3,'Y')
    line(c,[(x+6,y+16),(x+15,y+9),(63,34)],'S',4);line(c,[(x-3,y+32),(x-8,y+40)],'D',5);line(c,[(x+4,y+32),(x+9,y+40)],'D',5)
    c.outline();return c


def frame_character(f,n):
    c=Canvas();t=f/n
    # A fictional storybook character emerges from an open illustrated book.
    poly(c,[(5,40),(38,47),(75,40),(75,68),(40,75),(5,68)],'W');line(c,[(40,47),(40,75)],'N',2);c.rect(10,57,20,2,'N');c.rect(49,57,19,2,'N');c.rect(10,63,18,2,'N');c.rect(49,63,16,2,'N')
    d=round(9*min(1,t*1.7));y=18-d
    poly(c,[(24,y+12),(39,y),(55,y+12)],'P');c.rect(23,y+12,34,4,'p');c.rect(30,y+16,20,17,'S');c.rect(33,y+22,4,4,'K');c.rect(43,y+22,4,4,'K');line(c,[(33,y+29),(40,y+31),(47,y+29)],'K',1)
    poly(c,[(30,y+33),(50,y+33),(58,y+49),(22,y+49)],'B');c.rect(37,y+35,5,12,'Y');line(c,[(53,y+36),(63,y+27)],'H',3);c.rect(62,y+23,5,5,'Y')
    c.outline();return c

ROYALTY_PEOPLE={
 'king':(frame_king,'A crowned king sits on a throne and holds a royal sceptre.'),
 'queen':(frame_queen,'A crowned queen wears a ceremonial robe and holds a royal orb.'),
 'prince':(frame_prince,'A young royal wears a small coronet and ceremonial sash.'),
 'princess':(frame_princess,'A young royal wears a tiara and formal ceremonial clothing.'),
 'bride':(frame_bride,'A bride wearing a wedding veil carries a bouquet.'),
 'celebrity':(frame_celebrity,'A public figure poses on a red carpet amid camera flashes.'),
 'hero':(frame_hero,'A rescuer helps a stranded animal down from a tree.'),
 'character':(frame_character,'A fictional storybook character emerges from an illustrated book; personatge sense.'),
}
