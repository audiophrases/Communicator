"""Facial and vocal actions, with distinct visible expression changes."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def face(c,shirt='P',hair='H'):
    draw_portrait(c,40,9,shirt=shirt,shirt_sh={'P':'p','G':'g','B':'b'}[shirt],hair=hair,expr='neutral')
    c.rect(28,30,24,12,'E')


def frame_smile(f,n):
    t=f/n;c=Canvas();face(c,'G')
    p=progress(t,.12,.55);d=round(3*p)
    line(c,[(31,36-d),(35,36),(40,36+d//2),(45,36),(49,36-d)],'K',2)
    if t>.55:
        c.rect(25,31,4,3,'S');c.rect(51,31,4,3,'S')
    c.outline();return c


def frame_laugh(f,n):
    t=f/n;c=Canvas();face(c,'P','A')
    h=round(6+3*sin(t*8*pi))
    poly(c,[(30,31),(50,31),(48,31+h),(43,35+h),(37,35+h),(32,31+h)],'K')
    c.rect(33,31,14,3,'W');c.rect(37,32+h,6,2,'R')
    for x in (24,48):
        c.rect(x,22,10,5,'E');line(c,[(x,25),(x+5,22),(x+10,25)],'K',2)
    for i,x in enumerate((7,66)):
        y=round(23+2*sin(t*8*pi+i))
        line(c,[(x,y),(x+5,y+4)],'O',2);line(c,[(x,y+11),(x+5,y+10)],'O',2)
    c.outline();return c


def frame_cry(f,n):
    t=f/n;c=Canvas();face(c,'B','H')
    line(c,[(32,40),(36,35),(44,35),(48,40)],'K',2)
    line(c,[(24,19),(31,16),(34,16)],'H',2)
    line(c,[(46,16),(49,16),(56,19)],'H',2)
    for i,x in enumerate((27,52)):
        y=27+((round(t*30)+i*13)%26)
        poly(c,[(x,y),(x-3,y+6),(x-2,y+9),(x+2,y+9),(x+3,y+6)],'C')
        c.rect(x-1,y+5,1,3,'W')
    c.outline();return c


def frame_sing(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,27,24,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    c.rect(18,46,19,10,'E')
    h=round(5+3*sin(t*6*pi));c.rect(22,47,10,h,'K');c.rect(23,47,8,2,'W')
    # Musical notes emerge and rise from the singer, distinguishing singing from speech.
    for i,(x,y) in enumerate(((51,32),(43,7),(64,5))):
        if t>=i*.20:
            y-=round(2*sin(t*3*pi+i))
            poly(c,[(x,y+11),(x+3,y+8),(x+8,y+8),(x+9,y+12),(x+6,y+16),(x+1,y+16)],'B')
            c.rect(x+7,y,3,13,'B');c.rect(x+9,y,5,3,'B')
    c.outline();return c


ACTION_EXPRESSION={
 'smile':(frame_smile,'A neutral mouth gradually becomes a visible upward smile.'),
 'laugh':(frame_laugh,'Eyes squeeze shut and an open laughing mouth changes with rhythmic movement.'),
 'cry':(frame_cry,'A sad face produces falling blue tears.'),
 'sing':(frame_sing,'A singer articulates with musical notes rising beside the face.'),
}
