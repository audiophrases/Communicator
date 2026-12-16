"""Individually drawn colour examples, with dominant target hues. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_red(f,n):
    c=Canvas();t=f/n
    # The red surface of a paint swatch dominates the image; a brush applies the same hue.
    c.rect(6,7,68,66,'N');c.rect(9,10,62,60,'R');c.rect(9,60,62,10,'r');c.rect(12,13,56,4,'M')
    x=17+round(24*sin(t*pi));poly(c,[(x,44),(x+18,44),(x+15,67),(x+3,67)],'r');c.rect(x,37,18,8,'N');c.rect(x+6,19,6,20,'H');c.rect(x+8,21,2,15,'T');c.outline();return c


def frame_blue(f,n):
    c=Canvas();t=f/n
    # A predominantly blue fabric sample has gently moving folds.
    c.rect(7,7,66,66,'B');d=round(4*sin(t*2*pi));poly(c,[(7,7),(27,7),(23+d,34),(28,73),(7,73)],'b');poly(c,[(38,7),(49,7),(45-d,36),(51,73),(38,73),(33-d,36)],'C');poly(c,[(58,7),(73,7),(73,73),(63,73),(58+d,34)],'b');line(c,[(12,68),(68,68)],'B',3);c.outline();return c


def frame_green(f,n):
    c=Canvas();t=f/n
    # Green pigment is foregrounded in a large swatch with a leaf-shaped example.
    c.rect(6,6,68,68,'G');c.rect(10,10,60,60,'G');c.rect(10,64,60,6,'g');d=round(3*sin(t*2*pi))
    poly(c,[(18,55),(22,28),(42,17+d),(65,15+d),(60,42),(43,59),(26,60)],'g');line(c,[(21,60),(53,27+d)],'L',3);line(c,[(34,47),(29,32)],'L',2);line(c,[(44,37),(59,38+d)],'L',2);c.outline();return c


def frame_yellow(f,n):
    c=Canvas();t=f/n
    # A broad yellow swatch with a sun motif, without introducing competing hues.
    c.rect(6,6,68,68,'Y');c.rect(10,10,60,60,'Y');x=y=40;r=18;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'L')
    d=round(3*sin(t*2*pi))
    for i in range(8):a=i*pi/4;line(c,[(40+round(23*cos(a)),40+round(23*sin(a))),(40+round((28+d)*cos(a)),40+round((28+d)*sin(a)))],'y',3)
    c.outline();return c


def frame_orange(f,n):
    c=Canvas();t=f/n
    # A dominant orange surface and matching paint roller emphasize the colour, not the fruit.
    c.rect(6,6,68,68,'O');c.rect(10,10,60,60,'O');d=round(12*sin(t*pi));y=18+d;c.rect(13,13,54,y-13,'o');c.rect(14,y,46,16,'O');c.rect(14,y,46,3,'Y');c.rect(60,y+3,6,10,'N');line(c,[(66,y+8),(69,y+8),(69,y+25),(40,y+25),(40,y+32)],'D',3);c.rect(36,y+31,8,12,'H');c.outline();return c


def frame_pink(f,n):
    c=Canvas();t=f/n
    # A pink swatch contains a heart made from a darker shade of pink.
    c.rect(6,6,68,68,'M');d=round(3*sin(t*pi));x=y=40
    poly(c,[(x,y-12-d),(x-12-d,y-23-d),(x-23-d,y-16-d),(x-25-d,y-3),(x-17-d,y+11),(x,y+25+d),(x+17+d,y+11),(x+25+d,y-3),(x+23+d,y-16-d),(x+12+d,y-23-d)],'m');line(c,[(18-d,33),(19-d,27),(25-d,23-d)],'L',3);c.outline();return c


def frame_purple(f,n):
    c=Canvas();t=f/n
    # Purple ink forms an expanding pool within a purple colour sample.
    c.rect(6,6,68,68,'P');r=19+round(4*sin(t*pi));poly(c,[(40+round(r*cos(a*pi/24)),40+round(r*sin(a*pi/24))) for a in range(48)],'p');r-=5;poly(c,[(40+round(r*cos(a*pi/24)),40+round(r*sin(a*pi/24))) for a in range(48)],'P');line(c,[(29,31),(35,26),(43,25)],'M',3);c.outline();return c


def frame_brown(f,n):
    c=Canvas();t=f/n
    # A broad brown swatch uses wood-like shading within the target hue family.
    c.rect(6,6,68,68,'H');c.rect(11,11,58,58,'T');c.rect(16,16,48,48,'H');d=round(2*sin(t*2*pi));line(c,[(20,23),(33,20+d),(43,24+d),(59,21)],'T',3);line(c,[(20,38),(33,35+d),(43,39+d),(59,36)],'T',3);line(c,[(20,53),(33,50+d),(43,54+d),(59,51)],'T',3);c.outline();return c

THINGS_COLOURS={
 'red':(frame_red,'A large red paint sample is the dominant visual element, with a matching paintbrush.'),
 'blue':(frame_blue,'A predominantly blue fabric sample displays moving folds in blue shades.'),
 'green':(frame_green,'A large green swatch contains a darker green leaf motif.'),
 'yellow':(frame_yellow,'A broad yellow swatch contains a sun motif in related yellow shades.'),
 'orange':(frame_orange,'A dominant orange paint surface and roller represent the colour rather than the fruit.'),
 'pink':(frame_pink,'A pink swatch contains a moving heart in a darker pink shade.'),
 'purple':(frame_purple,'A broad purple swatch contains an expanding pool of purple ink.'),
 'brown':(frame_brown,'A large brown sample uses related brown shades and a subtle grain pattern.'),
}
