"""Individual appearance, colour and fashion concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_curly(f,n):
    c=Canvas();t=f/n
    # A portrait surrounded by individually shaped ringlets, rather than straight strands.
    poly(c,[(22,22),(31,13),(49,13),(59,23),(59,47),(50,58),(30,58),(21,47)],'E');poly(c,[(30,56),(50,56),(65,66),(69,74),(11,74),(15,66)],'B');c.rect(34,54,12,10,'E');d=round(2*sin(t*2*pi))
    for i,(x,y) in enumerate(((20,16),(31,10),(43,9),(55,14),(62,25),(63,38),(61,50),(18,28),(17,42),(20,53),(30,20),(43,18),(54,25))):
        q=d if i%2 else -d;r=9;poly(c,[(x+round(r*cos(a*pi/12)),y+q+round(r*sin(a*pi/12))) for a in range(24)],'H');pts=[(x+round((6-j*.22)*cos(j*.37)),y+q+round((6-j*.22)*sin(j*.37))) for j in range(24)];line(c,pts,'T',2)
    c.rect(29,35,5,4,'K');c.rect(46,35,5,4,'K');line(c,[(34,47),(40,50),(46,47)],'H',2);c.outline();return c


def frame_pale(f,n):
    c=Canvas();t=f/n
    # Two swatches of the same hue contrast saturated and pale pink fabric.
    poly(c,[(7,16),(32,12),(37,61),(12,67)],'M');poly(c,[(12,21),(29,18),(32,56),(16,61)],'m');poly(c,[(44,12),(69,16),(73,67),(48,61)],'L');poly(c,[(48,17),(65,21),(68,60),(52,56)],'W');d=round(3*sin(t*2*pi));poly(c,[(51,4+d),(62,4+d),(62,8+d),(68,8+d),(57,18+d),(46,8+d),(51,8+d)],'O');c.outline();return c


def frame_coloured(f,n):
    c=Canvas();t=f/n
    # An initially plain piece of fabric acquires distinct coloured sections.
    poly(c,[(8,19),(23,11),(40,19),(57,11),(72,19),(72,63),(57,72),(40,63),(23,72),(8,63)],'W');cols=('R','Y','G','B','P');u=min(1,t*1.35)
    for i,col in enumerate(cols):
        x=9+i*12;h=round(36*min(1,max(0,u*5-i)));y=25+(i%2)*4
        if h>0:c.rect(x,y,11,h,col)
    line(c,[(23,12),(23,71)],'N',1);line(c,[(57,12),(57,71)],'N',1);c.outline();return c


def frame_bright(f,n):
    c=Canvas();t=f/n
    # A vividly illuminated yellow garment stands out beside a muted garment.
    c.rect(5,5,70,69,'D');poly(c,[(8,23),(17,17),(23,21),(29,17),(38,23),(35,35),(29,31),(29,63),(15,63),(15,31),(11,35)],'n');poly(c,[(42,23),(51,17),(57,21),(63,17),(72,23),(69,35),(63,31),(63,63),(49,63),(49,31),(45,35)],'Y');line(c,[(51,18),(57,27),(63,18)],'L',2);d=round(3*sin(t*2*pi));line(c,[(46,11),(43-d,7)],'Y',2);line(c,[(68,13),(72+d,8)],'Y',2);line(c,[(56,12),(56,6+d)],'W',2);c.outline();return c


def frame_medium(f,n):
    c=Canvas();t=f/n
    # Three shirt sizes are aligned by their hems; the middle size is selected.
    for x,w,h,col in ((6,19,25,'C'),(29,22,34,'G'),(54,22,45,'B')):
        y=64-h;poly(c,[(x,y+5),(x+5,y),(x+w//2,y+4),(x+w-5,y),(x+w,y+5),(x+w-2,y+12),(x+w-5,y+10),(x+w-5,64),(x+5,64),(x+5,y+10),(x+2,y+12)],col);line(c,[(x+5,y),(x+w//2,y+8),(x+w-5,y)],'W',1)
    d=round(2*sin(t*2*pi));poly(c,[(37,10+d),(43,10+d),(43,19+d),(48,19+d),(40,27+d),(32,19+d),(37,19+d)],'O');c.rect(31,68,18,4,'Y');c.outline();return c


def frame_old_fashioned(f,n):
    c=Canvas();t=f/n
    # An antique outfit on a dress form, with a high collar and long period skirt.
    c.rect(37,6,6,12,'H');poly(c,[(26,18),(34,14),(46,14),(54,18),(59,30),(51,36),(48,30),(48,40),(32,40),(32,30),(29,36),(21,30)],'P');c.rect(33,14,14,7,'W');c.rect(37,22,6,8,'L');c.rect(31,37,18,6,'H');poly(c,[(32,42),(48,42),(66,70),(14,70)],'P');poly(c,[(34,43),(40,43),(36,68),(23,68)],'M');poly(c,[(45,43),(49,43),(60,68),(47,68)],'p');c.rect(17,66,46,5,'L');d=round(2*sin(t*2*pi));line(c,[(25,55),(22-d,65)],'M',2);line(c,[(54,55),(58+d,65)],'p',2);c.rect(36,71,8,4,'H');c.outline();return c


def frame_fashionable(f,n):
    c=Canvas();t=f/n
    # A coordinated contemporary outfit is presented as a fashion example.
    c.rect(31,6,18,18,'S');c.rect(31,6,18,5,'A');c.rect(34,14,12,4,'D');poly(c,[(24,27),(33,23),(47,23),(56,27),(62,44),(53,49),(50,40),(50,49),(30,49),(30,40),(27,49),(18,44)],'T');poly(c,[(33,24),(40,34),(47,24),(45,45),(35,45)],'W');c.rect(29,48,22,5,'H');poly(c,[(29,53),(51,53),(55,70),(42,70),(40,60),(38,70),(25,70)],'D');c.rect(23,69,16,5,'N');c.rect(42,69,16,5,'N');d=round(3*sin(t*2*pi));line(c,[(55,33),(64,40+d),(64,49+d)],'S',4);c.rect(59,48+d,13,13,'P');line(c,[(61,48+d),(61,43+d),(69,43+d),(69,48+d)],'p',2);c.outline();return c


def frame_fashion(f,n):
    c=Canvas();t=f/n
    # Clothing designs on a sketchbook sit beside a mannequin and measuring tape.
    c.rect(5,9,38,61,'W');c.rect(5,9,4,61,'N');poly(c,[(13,21),(20,16),(27,20),(34,16),(39,22),(34,29),(30,25),(30,44),(17,44),(17,25),(12,29)],'P');poly(c,[(18,48),(29,48),(37,64),(10,64)],'M');c.rect(17,46,13,4,'p');c.rect(56,8,7,9,'H');poly(c,[(49,18),(59,15),(69,18),(73,28),(68,35),(65,48),(53,48),(50,35),(45,28)],'T');poly(c,[(49,18),(59,27),(69,18),(66,39),(52,39)],'R');c.rect(57,48,5,19,'H');c.rect(48,67,23,5,'D');d=round(4*sin(t*2*pi));line(c,[(48,32),(62,32),(70,37+d),(68,52+d)],'Y',3);c.outline();return c

CLOTHES_APPEARANCE={
 'curly':(frame_curly,'A portrait surrounded by individually shaped curling hair ringlets.'),
 'pale':(frame_pale,'A very light fabric swatch is highlighted beside a saturated swatch of a related hue.'),
 'coloured':(frame_coloured,'A plain fabric gains several distinct coloured sections.'),
 'bright':(frame_bright,'A vivid yellow garment stands out against a dark background beside a muted garment.'),
 'medium':(frame_medium,'Three clothing sizes are compared, with the middle size selected.'),
 'old-fashioned':(frame_old_fashioned,'An antique outfit with a high collar and long period skirt stands on a dress form.'),
 'fashionable':(frame_fashionable,'A coordinated contemporary outfit with sunglasses and a handbag illustrates a fashion example.'),
 'fashion':(frame_fashion,'Clothing designs, a dress form and measuring tape illustrate fashion design.'),
}
