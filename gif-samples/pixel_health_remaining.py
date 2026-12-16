"""Remaining body-page concepts. Each scene is individually authored."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cigarette(f,n):
    c=Canvas();t=f/n
    # Unlit cigarette: paper cylinder, tobacco end and textured filter.
    poly(c,[(9,46),(54,22),(62,36),(17,60)],'W')
    poly(c,[(9,46),(23,39),(31,53),(17,60)],'O')
    line(c,[(13,47),(20,57)],'y',2);line(c,[(19,43),(26,54)],'y',2)
    poly(c,[(54,22),(59,20),(64,25),(67,32),(62,36),(57,33)],'T')
    for x,y in [(59,25),(61,28),(63,31)]:c.rect(x,y,2,2,'H')
    line(c,[(32,40),(52,29)],'N',2)
    d=round(2*sin(t*2*pi));line(c,[(29,65+d),(59,49+d)],'D',2)
    c.rect(28,62+d,3,7,'D');c.rect(58,46+d,3,7,'D')
    c.outline();return c


def frame_smoke(f,n):
    c=Canvas();t=f/n
    # Smoke rises from a small extinguished candle and disperses.
    c.rect(26,46,28,25,'Y');c.rect(48,46,6,25,'y');c.rect(23,70,34,4,'T')
    c.rect(38,40,4,7,'K')
    for i in range(4):
        y=37-i*9-round(t*7);x=40+round(7*sin(t*2*pi+i*.9))
        if y>4:poly(c,[(x-5-i,y),(x-4-i,y-5),(x+3+i,y-7),(x+6+i,y-2),(x+4+i,y+3),(x-3-i,y+4)],'N' if i>1 else 'n')
    c.outline();return c


def frame_smoking(f,n):
    c=Canvas();t=f/n
    # Side-profile adult holding a cigarette, with a neutral public-health framing.
    poly(c,[(10,15),(21,8),(36,9),(45,19),(45,29),(53,35),(45,39),(45,47),(36,53),(19,50),(10,40)],'E')
    poly(c,[(10,34),(8,20),(15,10),(28,5),(39,10),(45,19),(28,17),(20,25),(20,38)],'h')
    c.rect(37,25,5,4,'K');line(c,[(42,43),(48,43)],'K',2)
    poly(c,[(19,50),(36,52),(48,64),(48,75),(7,75),(9,63)],'D')
    line(c,[(32,68),(52,64),(57,49)],'E',7)
    c.rect(47,42,18,4,'W');c.rect(47,42,5,4,'O');c.rect(64,42,2,4,'n')
    for i in range(3):
        x=65+round(3*sin(t*2*pi+i));y=34-i*9-round(t*3)
        poly(c,[(x-4,y),(x-3,y-4),(x+3,y-5),(x+6,y),(x+3,y+3),(x-3,y+3)],'N')
    c.outline();return c


def frame_mental(f,n):
    c=Canvas();t=f/n
    # Profile with brain and a changing thought pattern within the skull.
    poly(c,[(14,15),(26,6),(44,6),(57,15),(60,29),(68,41),(59,45),(59,55),(47,58),(47,73),(22,73),(22,56),(13,42),(10,29)],'E')
    poly(c,[(17,20),(26,13),(43,13),(52,21),(53,35),(44,44),(25,44),(17,35)],'P')
    line(c,[(21,23),(29,19),(35,25),(43,19),(49,25)],'M',3)
    line(c,[(21,34),(30,30),(37,38),(46,31)],'M',3)
    pts=[(25,21),(33,25),(43,20),(48,27),(44,35),(37,38),(30,32),(22,35)]
    x,y=pts[int(t*len(pts))];c.rect(x-1,y-1,4,4,'Y');c.rect(53,34,4,3,'K')
    c.outline();return c


def frame_physical(f,n):
    c=Canvas();t=f/n
    # Whole body moving, surrounded by anatomical location markers.
    d=round(5*sin(t*2*pi))
    poly(c,[(32,6),(47,6),(54,13),(54,24),(47,31),(32,31),(25,24),(25,13)],'S')
    c.rect(27,7,25,7,'H');c.rect(32,19,4,3,'K');c.rect(44,19,4,3,'K')
    poly(c,[(30,31),(49,31),(56,48),(50,56),(29,56),(24,48)],'B')
    line(c,[(28,35),(18,43),(9,37+d)],'S',7);line(c,[(51,35),(61,43),(70,37-d)],'S',7)
    line(c,[(34,55),(28,66),(18,73)],'D',9);line(c,[(45,55),(51,66),(61,73)],'D',9)
    for x,y in ((27,34),(52,34),(34,56),(45,56)):c.rect(x-2,y-2,5,5,'Y')
    c.outline();return c


def frame_sight(f,n):
    c=Canvas();t=f/n
    # Light from a visible object travels toward an eye.
    poly(c,[(4,39),(12,26),(24,22),(36,26),(44,39),(36,52),(24,56),(12,52)],'W')
    c.rect(21,27,15,24,'G');c.rect(26,32,8,14,'K');c.rect(27,33,3,4,'W')
    poly(c,[(58,28),(65,21),(72,28),(72,53),(58,53)],'R');c.rect(62,41,6,12,'T')
    d=round(t*13)
    for x in (47,52):
        line(c,[(x,32+d//3),(x-3,35+d//3),(x,38+d//3)],'Y',2)
    c.outline();return c


def frame_treat(f,n):
    c=Canvas();t=f/n
    # Clinician applies a dressing to another person's scraped knee.
    poly(c,[(10,16),(25,16),(37,31),(45,31),(49,39),(46,46),(31,46),(20,35),(10,30)],'S')
    poly(c,[(34,40),(47,39),(56,56),(68,61),(68,69),(47,69),(36,54)],'S')
    c.rect(34,32,9,7,'R')
    d=round(12*min(1,t*3));x=53-d;y=15+d
    poly(c,[(x+6,y-5),(x+18,y-5),(x+21,y+6),(x+16,y+15),(x+6,y+14)],'E')
    c.rect(x-5,y+5,16,10,'W');c.rect(x,y+7,6,6,'N')
    if t>.5:c.rect(30,30,17,12,'W');c.rect(35,33,7,6,'N')
    c.outline();return c

HEALTH_REMAINING={
 'cigarette':(frame_cigarette,'An isolated unlit cigarette with paper, filter and visible tobacco end.'),
 'smoke':(frame_smoke,'Grey smoke rises and disperses from an extinguished candle.'),
 'smoking':(frame_smoking,'An adult in profile holding a lit cigarette with rising smoke.'),
 'mental':(frame_mental,'A head in profile with an active brain and changing neural pattern.'),
 'physical':(frame_physical,'A full body in motion with highlighted joints.'),
 'sight':(frame_sight,'An eye receives light from a visible object.'),
 'treat':(frame_treat,'A clinician applies a dressing to an injured knee, representing medical treatment.'),
}
