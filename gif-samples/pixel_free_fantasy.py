"""Individually authored fantasy, suspense and horror illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ghost(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    c.rect(23,65,34,4,'N');poly(c,[(18,36+d),(18,24+d),(24,15+d),(32,10+d),(47,10+d),(56,15+d),(62,25+d),(62,36+d),(70,43+d),(65,50+d),(59,45+d),(59,61+d),(49,54+d),(40,63+d),(31,54+d),(21,61+d),(21,45+d),(15,50+d),(10,43+d)],'W');poly(c,[(21,38+d),(25,48+d),(25,54+d),(31,49+d),(40,57+d),(49,49+d),(55,54+d),(55,38+d),(52,53+d),(40,53+d),(29,47+d)],'N');c.rect(29,27+d,6,9,'D');c.rect(45,27+d,6,9,'D');c.rect(37,40+d,7,9,'D');c.outline();return c


def frame_giant(f,n):
    c=Canvas();t=f/n
    # A huge human figure towers over a normal-sized person and a small house.
    c.rect(5,71,70,3,'G');c.rect(8,51,17,20,'T');poly(c,[(5,51),(16,40),(28,51)],'R');c.rect(14,60,6,11,'H');c.rect(35,5,21,21,'E');c.rect(35,5,21,6,'H');c.rect(40,15,3,3,'D');c.rect(49,15,3,3,'D');c.rect(30,26,32,24,'G');c.rect(33,50,12,21,'D');c.rect(48,50,12,21,'D');d=round(4*sin(t*2*pi));line(c,[(32,29),(25,43),(23,52+d)],'E',7);line(c,[(60,29),(69,38),(72,32-d)],'E',7);c.rect(65,53,7,8,'S');c.rect(65,53,7,2,'A');c.rect(64,61,9,10,'B');c.outline();return c


def frame_magic(f,n):
    c=Canvas();t=f/n
    # A magician's wand conjures a rabbit from an initially empty top hat.
    c.rect(12,58,56,8,'D');c.rect(22,39,36,22,'K');c.rect(22,53,36,6,'P');c.rect(18,36,44,5,'D');u=min(1,max(0,(t-.15)*1.6));y=45-round(24*u)
    if u>0:
        c.rect(31,y-13,6,16,'W');c.rect(43,y-13,6,16,'W');c.rect(33,y-11,2,9,'M');c.rect(45,y-11,2,9,'M');poly(c,[(30,y),(49,y),(54,y+8),(49,y+16),(31,y+16),(26,y+8)],'W');c.rect(33,y+5,3,3,'D');c.rect(44,y+5,3,3,'D');c.rect(38,y+10,5,3,'M')
    d=round(4*sin(t*2*pi));line(c,[(68,7),(48,25+d)],'H',4);line(c,[(48,25+d),(53,20+d)],'W',4)
    for i,(x,yy) in enumerate(((15,14),(64,33),(21,25))):
        if (int(t*6)+i)%3!=0:c.rect(x-1,yy-4,3,9,'Y');c.rect(x-4,yy-1,9,3,'Y')
    c.outline();return c


def frame_imaginary(f,n):
    c=Canvas();t=f/n
    # A child imagines an impossible winged creature in a thought cloud.
    poly(c,[(20,12),(25,7),(38,8),(45,5),(58,9),(68,17),(72,29),(65,38),(51,42),(38,39),(23,42),(13,35),(10,23)],'W');c.rect(24,44,7,7,'W');c.rect(17,52,4,4,'W');c.rect(8,58,13,13,'S');c.rect(8,58,13,4,'H');c.rect(8,71,18,4,'B');c.rect(17,64,3,2,'D');d=round(4*sin(t*4*pi));poly(c,[(28,25),(18,15+d),(19,29),(30,33),(46,33),(56,23),(61,28),(55,36),(29,36)],'P');poly(c,[(39,25),(51,12-d),(57,13-d),(50,27)],'M');c.rect(47,24,10,7,'P');c.rect(53,25,2,2,'D');poly(c,[(49,24),(49,18),(54,24)],'Y');c.outline();return c


def frame_mystery(f,n):
    c=Canvas();t=f/n
    # A detective searches for the missing contents of a locked chest.
    c.rect(8,32,64,39,'T');poly(c,[(8,32),(15,20),(65,20),(72,32)],'H');c.rect(8,32,64,5,'O');c.rect(34,35,12,12,'Y');c.rect(38,39,4,5,'K');x=26+round(22*t);y=20;line(c,[(x+9,y+10),(x+22,y+23)],'H',6);pts=[(x+round(12*cos(a*pi/24)),y+round(12*sin(a*pi/24))) for a in range(49)];line(c,pts,'B',4);line(c,[(x-4,y-4),(x,y-8),(x+6,y-5),(x+6,y),(x,y+4)],'D',2);c.rect(x-1,y+7,3,3,'D');c.outline();return c


def frame_horror(f,n):
    c=Canvas();t=f/n
    # A horror film screen reveals a looming monster behind a creaking doorway.
    c.rect(5,9,70,62,'D');c.rect(9,13,62,54,'p');c.rect(27,18,31,45,'H');c.rect(31,22,23,41,'K');u=min(1,t*1.35);w=round(22*(1-u));poly(c,[(31,22),(31+w,25),(31+w,60),(31,63)],'T');
    if w<15:
        c.rect(39,31,5,4,'R');c.rect(48,31,5,4,'R');poly(c,[(35,48),(38,41),(42,49),(46,41),(50,49),(53,42),(55,51)],'W')
    c.rect(12,15,8,2,'N');c.rect(12,15,2,8,'N');c.rect(60,15,8,2,'N');c.rect(66,15,2,8,'N');c.outline();return c


def frame_scary(f,n):
    c=Canvas();t=f/n
    # A frightened child recoils as a jack-o-lantern lights up unexpectedly.
    d=round(4*max(0,sin(t*2*pi)));poly(c,[(9,23),(14,13),(27,12),(35,20),(35,38),(28,47),(15,47),(9,37)],'S');poly(c,[(9,25),(8,16),(15,9),(28,9),(36,17),(30,22),(19,17),(13,25)],'H');c.rect(15,28,5,6,'W');c.rect(27,28,5,6,'W');c.rect(18,29,2,4,'D');c.rect(30,29,2,4,'D');c.rect(20,37,8,7,'r');poly(c,[(14,47),(29,47),(39,68),(5,68)],'B');line(c,[(29,50),(34,39-d),(30,32-d)],'S',4);poly(c,[(45,38),(53,32),(66,34),(74,44),(73,58),(63,66),(49,64),(42,53)],'O');c.rect(57,27,6,9,'G');poly(c,[(47,46),(54,39),(58,47)],'Y' if d>1 else 'D');poly(c,[(61,46),(66,39),(71,47)],'Y' if d>1 else 'D');poly(c,[(48,53),(54,56),(60,52),(65,56),(71,52),(65,61),(54,61)],'Y' if d>1 else 'D');c.outline();return c


def frame_frightening(f,n):
    c=Canvas();t=f/n
    # A growing spider shadow is cast on a wall by a small spider and a lamp.
    c.rect(6,7,68,66,'L');c.rect(6,66,68,7,'T');c.rect(10,48,5,18,'N');poly(c,[(6,37),(19,37),(24,49),(5,49)],'Y');d=round(7*min(1,t*1.4));x=48;y=32;poly(c,[(x-7-d,y-6-d),(x+7+d,y-6-d),(x+10+d,y+5+d),(x,y+12+d),(x-10-d,y+5+d)],'D');
    for i in range(4):
        yy=y-6+i*5
        for s in (-1,1):line(c,[(x+s*(5+d),yy),(x+s*(13+d),yy-5),(x+s*(18+d),yy+2)],'D',3)
    c.rect(30,59,6,5,'H');
    for s in (-1,1):
        for i in range(3):line(c,[(33,60+i),(33+s*6,57+i*3)],'H',1)
    c.outline();return c

FREE_FANTASY={
 'ghost':(frame_ghost,'A white floating ghost has a trailing cloth-like outline.'),
 'giant':(frame_giant,'A giant human towers over a small house and a normal-sized person.'),
 'magic':(frame_magic,'A wand conjures a rabbit out of a magician’s top hat.'),
 'imaginary':(frame_imaginary,'A child imagines a fantastical winged creature in a thought cloud.'),
 'mystery':(frame_mystery,'A magnifying glass and question mark investigate a locked chest.'),
 'horror':(frame_horror,'A horror movie screen reveals an ominous monster behind a doorway.'),
 'scary':(frame_scary,'A child recoils from an unexpectedly illuminated jack-o-lantern.'),
 'frightening':(frame_frightening,'A large spider shadow grows ominously on a wall.'),
}
