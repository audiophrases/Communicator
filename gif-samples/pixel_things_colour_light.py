"""Individual colour, light and visibility scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_black(f,n):
    c=Canvas();t=f/n
    # An almost entirely black swatch with a small moving charcoal reflection.
    c.rect(5,5,70,70,'N');c.rect(8,8,64,64,'K');d=round(8*sin(t*pi));poly(c,[(15+d,18),(22+d,18),(15+d,35),(12+d,35)],'D');c.outline();return c


def frame_white(f,n):
    c=Canvas();t=f/n
    # White occupies nearly the entire framed sample, with a lightly shaded fold.
    c.rect(5,5,70,70,'N');c.rect(8,8,64,64,'W');d=round(3*sin(t*2*pi));poly(c,[(55,72),(72,55+d),(72,72)],'N');poly(c,[(55,72),(55,55+d),(72,55+d)],'W');line(c,[(55,72),(72,55+d)],'N',1);c.outline();return c


def frame_grey(f,n):
    c=Canvas();t=f/n
    # A neutral grey sample shows a gentle tonal variation without chromatic colors.
    c.rect(6,6,68,68,'n');c.rect(10,10,60,60,'N');c.rect(14,14,52,52,'n');d=round(5*sin(t*pi));poly(c,[(19+d,14),(27+d,14),(53+d,66),(45+d,66)],'N');c.outline();return c


def frame_colour(f,n):
    c=Canvas();t=f/n
    # An artist's palette contains several distinct paint colors.
    poly(c,[(7,34),(14,17),(31,8),(52,8),(69,20),(75,36),(69,53),(53,64),(30,70),(15,63),(7,49)],'T');poly(c,[(48,42),(54,36),(63,39),(66,47),(59,54),(50,52)],'W')
    for i,(x,y,col) in enumerate(((24,21,'R'),(43,18,'Y'),(60,28,'G'),(19,40,'B'),(32,56,'P'),(16,54,'M'))):
        poly(c,[(x-7,y),(x-4,y-6),(x+4,y-6),(x+7,y),(x+4,y+6),(x-4,y+6)],col)
    d=round(4*sin(t*pi));line(c,[(37,40),(66,9+d)],'H',5);line(c,[(37,40),(42,34)],'B',5);c.outline();return c


def frame_dark(f,n):
    c=Canvas();t=f/n
    # A room loses illumination as a small lamp is switched off.
    lit=t<.3 or t>.85
    c.rect(5,5,70,70,'L' if lit else 'K');c.rect(5,61,70,14,'T' if lit else 'D');c.rect(10,12,25,30,'N' if lit else 'D');c.rect(13,15,19,24,'B' if lit else 'K');c.rect(21,15,3,24,'N' if lit else 'D')
    c.rect(51,34,4,27,'H' if lit else 'n');poly(c,[(44,22),(62,22),(69,37),(37,37)],'Y' if lit else 'D');c.rect(43,61,20,4,'H' if lit else 'n')
    if lit:poly(c,[(40,38),(66,38),(72,60),(34,60)],'Y')
    c.outline();return c


def frame_air(f,n):
    c=Canvas();t=f/n
    # Air is made visible through the motion of a lightweight feather and pale flow lines.
    d=round(5*sin(t*2*pi));poly(c,[(20,48+d),(28,31+d),(45,19+d),(63,17+d),(61,28+d),(52,44+d),(37,55+d),(20,58+d)],'W');line(c,[(13,65+d),(55,24+d)],'N',3)
    for i in range(5):line(c,[(24+i*6,48+d-i*5),(31+i*6,51+d-i*5)],'N',1)
    for i,y in enumerate((13,32,66)):
        x=6+round(8*sin(t*2*pi+i));line(c,[(x,y),(x+15,y),(x+22,y-3),(x+32,y-3)],'C',2)
    c.outline();return c


def frame_fire(f,n):
    c=Canvas();t=f/n
    # A campfire has clearly identifiable logs and a changing flame silhouette.
    line(c,[(12,66),(64,52)],'H',10);line(c,[(16,52),(67,66)],'T',10);line(c,[(19,52),(63,64)],'L',2)
    d=round(5*sin(t*4*pi));poly(c,[(16,55),(12,42),(23,29),(25,41),(34,22),(40,5+d),(47,25),(53,34),(60,19-d),(67,43),(63,57),(51,63),(29,63)],'R');poly(c,[(25,55),(22,46),(34,37),(40,21-d),(48,42),(54,31+d),(58,48),(54,58),(43,63),(32,61)],'O');poly(c,[(34,56),(31,49),(41,36+d),(48,51),(46,58),(40,61)],'Y')
    c.outline();return c


def frame_ice(f,n):
    c=Canvas();t=f/n
    # Three translucent ice cubes slowly release small meltwater droplets.
    for x,y in ((10,35),(38,37),(24,12)):
        poly(c,[(x,y+8),(x+17,y),(x+34,y+8),(x+34,y+29),(x+17,y+37),(x,y+29)],'C');poly(c,[(x,y+8),(x+17,y),(x+34,y+8),(x+17,y+16)],'W');poly(c,[(x+17,y+16),(x+34,y+8),(x+34,y+29),(x+17,y+37)],'B');line(c,[(x+4,y+12),(x+4,y+25)],'W',3)
    d=round(3*sin(t*pi));c.rect(7,73,66,2,'C');c.rect(14,70-d,3,3,'B');c.rect(63,68+d,3,4,'B');c.outline();return c

COLOUR_LIGHT={
 'black':(frame_black,'A nearly solid black colour sample contains only a small charcoal highlight.'),
 'white':(frame_white,'A predominantly white colour sample has a small shaded corner fold.'),
 'grey':(frame_grey,'A neutral grey sample shows related grey shades without other colours.'),
 'colour':(frame_colour,'An artist palette displays a collection of distinct paint colours.'),
 'dark':(frame_dark,'An interior room becomes dark when its lamp is switched off.'),
 'air':(frame_air,'A lightweight feather moves in an otherwise invisible airflow.'),
 'fire':(frame_fire,'A campfire has burning logs and individually moving red, orange and yellow flames.'),
 'ice':(frame_ice,'Three translucent frozen water cubes release small meltwater droplets.'),
}
