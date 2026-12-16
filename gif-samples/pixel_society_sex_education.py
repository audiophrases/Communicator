"""Non-explicit educational illustrations of sex-related vocabulary. Pending review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_sex(f,n):
    c=Canvas();t=f/n
    # Conventional biological-sex symbols, presented as educational examples.
    for cx,col in ((22,'P'),(54,'B')):
        pts=[(cx+round(12*cos(a*pi/24)),36+round(12*sin(a*pi/24))) for a in range(49)];line(c,pts,col,5)
    line(c,[(22,48),(22,66)],'P',5);line(c,[(13,58),(31,58)],'P',5)
    line(c,[(63,27),(72,18)],'B',5);line(c,[(61,18),(72,18),(72,29)],'B',5)
    d=round(2*sin(t*2*pi));line(c,[(6,20+d),(6,13+d),(35,13+d)],'N',2);line(c,[(43,13+d),(49,13+d)],'N',2);c.outline();return c


def frame_sexual(f,n):
    c=Canvas();t=f/n
    # Two adult partners and a shared heart suggest intimacy and mutual affection.
    # No sexual act or nudity is depicted.
    for x,col,skin,hair in ((18,'G','E','h'),(62,'P','S','H')):
        c.rect(x-9,24,19,21,skin);c.rect(x-9,24,19,6,hair);c.rect(x-12,45,25,25,col);c.rect(x-4,33,3,3,'D');c.rect(x+3,33,3,3,'D');line(c,[(x-4,39),(x,41),(x+4,39)],'H',1)
    d=round(2*sin(t*2*pi));poly(c,[(40,45+d),(27,33+d),(27,26+d),(33,21+d),(40,27+d),(47,21+d),(53,26+d),(53,33+d)],'M');line(c,[(29,49),(34,53),(39,50)],'E',4);line(c,[(51,49),(46,53),(41,50)],'S',4);c.outline();return c

SOCIETY_SEX_EDUCATION={
 'sex':(frame_sex,'Conventional biological-sex symbols illustrate the classification sense of sex, without implying that all sex characteristics are binary.'),
 'sexual':(frame_sexual,'Two adult partners and a shared heart suggest intimate attraction; the distinction from romantic affection requires contextual review.'),
}
