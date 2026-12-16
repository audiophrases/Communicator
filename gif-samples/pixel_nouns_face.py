"""Facial anatomy: isolated, recognisable body parts and restrained natural motion."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi


def frame_eye(f,n):
    t=f/n;c=Canvas()
    # Enlarged single eye with a natural blink and moving pupil.
    poly(c,[(5,40),(15,29),(26,23),(42,21),(56,25),(68,32),(75,40),(65,49),(52,56),(28,57),(15,50)],'S')
    if .43<t<.56:
        line(c,[(10,40),(25,46),(40,48),(55,45),(70,40)],'K',3)
    else:
        poly(c,[(10,40),(22,31),(38,27),(53,30),(69,40),(54,48),(39,51),(23,48)],'W')
        x=round(39+5*sin(t*2*pi))
        poly(c,[(x-8,30),(x+8,30),(x+12,35),(x+12,44),(x+7,49),(x-7,49),(x-12,44),(x-12,35)],'B')
        c.rect(x-5,34,10,12,'K');c.rect(x-3,35,4,4,'W')
        line(c,[(10,40),(22,30),(38,26),(53,29),(69,40)],'K',2)
    line(c,[(17,16),(30,12),(45,12),(59,16)],'H',5)
    c.outline();return c


def frame_ear(f,n):
    t=f/n;c=Canvas()
    poly(c,[(26,7),(45,5),(58,11),(65,22),(65,36),(56,49),(49,58),(47,68),(39,74),(29,71),(24,63),(26,51),(19,38),(18,24)],'S')
    line(c,[(28,40),(25,28),(29,18),(39,13),(49,16),(55,24),(54,34),(46,42),(40,51)],'e',5)
    poly(c,[(34,29),(43,24),(49,29),(47,36),(40,41),(35,38)],'T')
    line(c,[(29,48),(35,46),(40,51),(36,58)],'e',4)
    # Subtle pulse highlights the anatomical outline, without implying a listening action.
    if .3<t<.72:line(c,[(68,23),(72,32),(70,42)],'Y',2)
    c.outline();return c


def frame_nose(f,n):
    t=f/n;c=Canvas()
    # Isolated frontal nose: bridge, tip and two nostrils.
    poly(c,[(33,6),(47,6),(48,24),(53,36),(62,47),(63,56),(56,64),(46,65),(40,70),(33,65),(23,64),(17,56),(18,48),(27,36),(31,24)],'S')
    poly(c,[(35,10),(40,10),(39,39),(31,48),(29,56),(23,54),(27,44)],'E')
    poly(c,[(46,17),(48,35),(55,46),(59,54),(53,61),(44,61),(47,51)],'e')
    c.rect(23,56,11,5,'T');c.rect(47,56,11,5,'T')
    c.rect(34,49,12,5,'E')
    if .3<t<.7:line(c,[(33,73),(40,75),(47,73)],'Y',2)
    c.outline();return c


NOUNS_FACE={
 'eye':(frame_eye,'An enlarged single eye with iris, pupil, eyebrow and a natural blink.'),
 'ear':(frame_ear,'An isolated external human ear with recognisable outer and inner contours.'),
 'nose':(frame_nose,'An isolated frontal human nose showing the bridge, tip and nostrils.'),
}
