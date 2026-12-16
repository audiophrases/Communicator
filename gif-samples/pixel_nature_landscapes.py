"""Individually drawn natural landscapes and geographical features. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_mountain(f,n):
    c=Canvas();t=f/n
    poly(c,[(5,69),(21,42),(40,7),(58,38),(75,69)],'N');poly(c,[(40,7),(58,38),(75,69),(48,69),(46,44)],'D');poly(c,[(26,32),(40,7),(54,32),(46,28),(40,35),(34,27)],'W');poly(c,[(6,69),(20,56),(31,62),(42,56),(59,62),(74,69),(74,74),(6,74)],'G')
    d=round(4*sin(t*2*pi));c.rect(8+d,15,16,5,'N');c.rect(12+d,11,8,7,'W');c.rect(8+d,15,16,3,'W');c.outline();return c


def frame_forest(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(5,60,70,14,'g')
    # Numerous overlapping trees establish a forest rather than a single tree.
    for i,(x,y,h,w) in enumerate(((15,9,38,12),(37,6,42,13),(61,11,40,13),(25,23,47,16),(55,24,46,16),(8,34,36,11),(72,35,36,11))):
        d=round(2*sin(t*2*pi+i));c.rect(x-2,y+h-10,5,14,'H');poly(c,[(x+d,y),(x-w,y+h-7),(x+w,y+h-7)],'g' if i<3 else 'G');poly(c,[(x+d,y),(x-w,y+h-7),(x,y+h-7)],'G' if i<3 else 'g');line(c,[(x-w+3,y+h-12),(x+w-3,y+h-12)],'g',2)
    c.outline();return c


def frame_tree(f,n):
    c=Canvas();t=f/n
    d=round(2*sin(t*2*pi));poly(c,[(32,40),(47,40),(47,63),(55,73),(25,73),(33,63)],'H');line(c,[(38,46),(38,67)],'T',3);line(c,[(39,53),(25,35)],'H',5);line(c,[(42,51),(56,31)],'H',5)
    poly(c,[(10+d,31),(10+d,20),(20+d,12),(31+d,12),(38+d,5),(49+d,7),(57+d,15),(67+d,17),(72+d,29),(66+d,40),(55+d,45),(42+d,43),(30+d,48),(17+d,43)],'G');poly(c,[(15+d,22),(24+d,15),(34+d,17),(41+d,11),(51+d,14),(57+d,23),(44+d,26),(31+d,23),(21+d,29)],'g');c.rect(14,73,52,3,'G');c.outline();return c


def frame_river(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'G');poly(c,[(29,5),(44,5),(48,16),(38,28),(39,37),(59,47),(65,60),(56,75),(24,75),(34,62),(29,50),(15,39),(15,27),(29,16)],'T');poly(c,[(32,5),(41,5),(44,16),(34,28),(35,40),(55,50),(60,60),(50,75),(29,75),(38,61),(33,48),(19,38),(19,29),(33,16)],'B')
    for i in range(5):
        y=7+int((t*32+i*15)%65);x=38 if y<20 else 26 if y<40 else 47 if y<58 else 42;c.rect(x-3,y,8,2,'C')
    for x,y in ((11,12),(62,17),(10,56),(70,39)):c.rect(x,y+7,3,7,'H');poly(c,[(x+1,y),(x-6,y+9),(x+8,y+9)],'g')
    c.outline();return c


def frame_lake(f,n):
    c=Canvas();t=f/n
    # An inland body of water is fully enclosed by visible land.
    c.rect(5,5,70,70,'G');poly(c,[(12,29),(20,15),(40,10),(60,18),(70,33),(65,55),(49,68),(28,66),(12,52)],'T');poly(c,[(15,30),(23,19),(40,15),(57,21),(66,34),(61,53),(47,63),(30,61),(16,50)],'B')
    for i,(x,y,w) in enumerate(((24,29,25),(35,39,22),(20,50,20),(38,56,15))):d=round(3*sin(t*2*pi+i));c.rect(x+d,y,w,2,'C')
    for x,y in ((12,11),(61,8),(9,60),(66,58)):c.rect(x,y+7,3,7,'H');poly(c,[(x+1,y),(x-5,y+9),(x+7,y+9)],'g')
    c.outline();return c


def frame_sea(f,n):
    c=Canvas();t=f/n
    # A broad open sea extends to the horizon, with rolling waves and no enclosing shore.
    c.rect(5,5,70,30,'C');c.rect(5,35,70,39,'B');c.rect(5,35,70,2,'b');c.rect(58,13,9,9,'Y')
    for i,y in enumerate((43,54,67)):
        pts=[(x,y+round((2+i)*sin(x*.22+t*2*pi+i))) for x in range(6,75)];line(c,pts,'C',3);line(c,pts[10:24],'W',2)
    c.outline();return c


def frame_island(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'B');poly(c,[(12,44),(23,30),(43,26),(62,34),(70,48),(59,59),(39,65),(19,58)],'Y');poly(c,[(19,43),(29,33),(43,31),(56,38),(61,48),(53,53),(37,58),(23,51)],'G');line(c,[(39,49),(39,24),(44,15)],'H',4)
    d=round(2*sin(t*2*pi));poly(c,[(44,15),(28,12),(21,18+d),(39,19),(25,26+d),(41,22),(46,36),(49,22),(64,25-d),(55,17),(65,13-d),(52,11)],'g')
    for i,(x,y) in enumerate(((8,20),(51,66),(8,66),(57,22))):d=round(3*sin(t*2*pi+i));c.rect(x+d,y,11,2,'C')
    c.outline();return c


def frame_land(f,n):
    c=Canvas();t=f/n
    # Solid ground is contrasted with adjacent water, highlighting the land surface.
    c.rect(5,5,70,70,'B');poly(c,[(5,5),(52,5),(48,17),(60,31),(54,44),(65,53),(60,75),(5,75)],'T');poly(c,[(5,5),(47,5),(43,18),(55,31),(49,43),(59,54),(55,75),(5,75)],'G');poly(c,[(8,20),(21,8),(34,20)],'g');poly(c,[(17,20),(21,8),(25,20)],'L');c.rect(14,41,17,14,'T');poly(c,[(11,41),(23,30),(34,41)],'R');c.rect(21,46,5,9,'H')
    d=round(2*sin(t*2*pi));line(c,[(42,14+d),(42,32+d)],'O',3);poly(c,[(35,27+d),(49,27+d),(42,37+d)],'O');c.outline();return c

NATURE_LANDSCAPES={
 'mountain':(frame_mountain,'A prominent steep mountain peak has a snow-covered summit.'),
 'forest':(frame_forest,'Many overlapping trees form a dense forest.'),
 'tree':(frame_tree,'One mature tree has a thick trunk, branches and a leafy crown.'),
 'river':(frame_river,'A winding channel carries moving water through surrounding land.'),
 'lake':(frame_lake,'An inland body of water is completely surrounded by land.'),
 'sea':(frame_sea,'Open water extends to the horizon with broad moving waves.'),
 'island':(frame_island,'A small landmass with vegetation is surrounded on every side by water.'),
 'land':(frame_land,'A solid green land surface is emphasized beside a contrasting body of water.'),
}
