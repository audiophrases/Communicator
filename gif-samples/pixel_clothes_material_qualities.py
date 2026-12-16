"""Individually drawn jewellery, metals and surface qualities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_diamond(f,n):
    c=Canvas();t=f/n
    # A faceted brilliant-cut diamond, with changing reflections across individual facets.
    poly(c,[(7,28),(22,12),(58,12),(73,28),(40,71)],'C');poly(c,[(7,28),(22,12),(29,28)],'W');poly(c,[(22,12),(40,12),(29,28)],'N');poly(c,[(40,12),(58,12),(51,28)],'W');poly(c,[(58,12),(73,28),(51,28)],'B');poly(c,[(29,28),(40,12),(51,28)],'L');poly(c,[(7,28),(29,28),(40,71)],'B');poly(c,[(29,28),(51,28),(40,71)],'W');poly(c,[(51,28),(73,28),(40,71)],'C');line(c,[(7,28),(73,28)],'N',1);d=round(8*sin(t*pi));x=53+d;y=19;line(c,[(x-5,y),(x+5,y)],'W',2);line(c,[(x,y-6),(x,y+6)],'W',2);c.outline();return c


def frame_gold(f,n):
    c=Canvas();t=f/n
    # Two gold bullion bars have distinct yellow upper faces and amber shadowed sides.
    poly(c,[(8,43),(48,25),(72,36),(74,55),(33,73),(8,62)],'y');poly(c,[(8,43),(48,25),(72,36),(32,55)],'Y');poly(c,[(32,55),(72,36),(74,55),(33,73)],'O');poly(c,[(12,29),(43,15),(62,23),(64,37),(33,52),(12,44)],'y');poly(c,[(12,29),(43,15),(62,23),(32,38)],'Y');poly(c,[(32,38),(62,23),(64,37),(33,52)],'O');line(c,[(18,29),(42,18),(55,23)],'L',3);d=round(14*sin(t*pi));line(c,[(37+d,53-d//2),(43+d,50-d//2),(49+d,47-d//2)],'L',2);c.outline();return c


def frame_silver(f,n):
    c=Canvas();t=f/n
    # A silver spoon displays a cool metallic finish and a moving narrow reflection.
    poly(c,[(24,11),(36,7),(48,11),(55,21),(56,31),(49,42),(43,45),(44,67),(40,74),(34,74),(30,67),(31,45),(24,40),(18,31),(18,21)],'N');poly(c,[(24,13),(36,10),(47,13),(51,22),(51,31),(45,38),(36,40),(27,35),(23,27),(24,20)],'W');poly(c,[(29,17),(39,15),(46,21),(46,31),(39,36),(30,32),(27,25)],'n');line(c,[(31,45),(35,50),(35,67)],'W',3);d=round(7*sin(t*2*pi));line(c,[(28+d,17),(33+d,22),(34+d,29)],'W',3);c.outline();return c


def frame_jewellery(f,n):
    c=Canvas();t=f/n
    # Necklace, ring and a matched pair of earrings represent the jewellery category.
    pts=[(39+round(31*cos(a*pi/36)),23+round(18*sin(a*pi/36))) for a in range(73)];line(c,pts,'Y',3);c.rect(36,39,6,6,'O');poly(c,[(31,47),(39,42),(47,47),(44,57),(34,57)],'P');poly(c,[(34,47),(39,44),(44,47),(39,51)],'M');pts=[(18+round(10*cos(a*pi/24)),64+round(8*sin(a*pi/24))) for a in range(49)];line(c,pts,'Y',4);poly(c,[(12,56),(18,50),(24,56),(18,61)],'C');
    for x in (56,69):
        line(c,[(x,44),(x-3,40),(x-6,43),(x-5,49),(x,53)],'Y',2);poly(c,[(x,51),(x-5,61),(x,68),(x+5,61)],'R');c.rect(x-1,55,2,4,'L')
    d=round(3*sin(t*2*pi));line(c,[(39-d,48),(42-d,48)],'W',2);c.outline();return c


def frame_rough(f,n):
    c=Canvas();t=f/n
    # A fingertip traces a visibly uneven, abrasive surface and repeatedly rises over bumps.
    pts=[(5,45),(11,39),(17,48),(24,36),(31,44),(39,33),(46,46),(54,39),(62,49),(69,36),(75,43)];poly(c,pts+[(75,73),(5,73)],'T');line(c,pts,'H',3)
    for i in range(17):x=9+(i*19)%63;y=51+(i*7)%18;poly(c,[(x-2,y),(x,y-3),(x+3,y+1),(x,y+3)],'H')
    x=8+round(45*t);y=28+round(4*sin(t*10*pi));poly(c,[(x,y),(x+7,y-14),(x+13,y-17),(x+18,y-13),(x+16,y-3),(x+10,y+10),(x+5,y+13),(x,y+8)],'S');c.rect(x+6,y-5,7,5,'L');c.outline();return c


def frame_smooth(f,n):
    c=Canvas();t=f/n
    # A fingertip glides evenly across an uninterrupted polished surface.
    poly(c,[(5,47),(75,47),(75,73),(5,73)],'N');c.rect(5,47,70,6,'C');c.rect(5,54,70,3,'W');c.rect(5,69,70,5,'n');x=7+round(46*t);poly(c,[(x,31),(x+7,17),(x+13,14),(x+18,18),(x+16,28),(x+10,41),(x+5,44),(x,39)],'E');c.rect(x+6,25,7,5,'S');line(c,[(10,42),(x-2,42)],'B',2) if x>14 else None;c.outline();return c


def frame_soft(f,n):
    c=Canvas();t=f/n
    # A pillow compresses beneath a hand and springs back as the pressure is released.
    d=round(11*abs(sin(t*pi)));poly(c,[(8,39),(22,31),(40,31+d),(58,31),(72,39),(70,62),(58,69),(21,69),(10,62)],'M');poly(c,[(13,42),(24,36),(40,36+d),(55,36),(67,42),(64,57),(55,63),(25,63),(15,57)],'L');line(c,[(15,48),(24,43),(30,47)],'M',2);line(c,[(65,48),(56,43),(50,47)],'M',2);poly(c,[(25,8+d),(43,8+d),(48,15+d),(56,21+d),(56,27+d),(42,29+d),(35,25+d),(27,27+d),(22,22+d)],'S');c.outline();return c


def frame_shiny(f,n):
    c=Canvas();t=f/n
    # A polished metal sphere shows a strong traveling specular highlight.
    r=29;poly(c,[(40+round(r*cos(a*pi/40)),40+round(r*sin(a*pi/40))) for a in range(80)],'N');poly(c,[(40+round(26*cos(a*pi/40)),43+round(26*sin(a*pi/40))) for a in range(81)],'n');poly(c,[(15,30),(25,15),(42,12),(54,19),(45,29),(28,34)],'W');poly(c,[(22,50),(38,54),(58,48),(65,42),(59,58),(43,66),(28,63)],'D');d=round(9*sin(t*2*pi));x=32+d;y=25;line(c,[(x-7,y),(x+7,y)],'W',3);line(c,[(x,y-9),(x,y+9)],'W',3);c.outline();return c

CLOTHES_MATERIAL_QUALITIES={
 'diamond':(frame_diamond,'A faceted brilliant-cut diamond displays moving reflections.'),
 'gold':(frame_gold,'Two yellow gold bullion bars display warm metallic reflections.'),
 'silver':(frame_silver,'A silver spoon displays a cool metallic finish and moving reflection.'),
 'jewellery':(frame_jewellery,'A necklace, ring and pair of earrings represent jewellery as a category.'),
 'rough':(frame_rough,'A fingertip passes over an uneven, abrasive surface.'),
 'smooth':(frame_smooth,'A fingertip glides evenly over an uninterrupted polished surface.'),
 'soft':(frame_soft,'A pillow compresses under a hand and springs back when released.'),
 'shiny':(frame_shiny,'A polished metallic sphere displays a strong moving specular highlight.'),
}
