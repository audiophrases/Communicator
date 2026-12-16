"""Individually authored emphasis and distribution concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_especially(f,n):
    c=Canvas();t=f/n
    # A display contains three desserts, with a special preference for the central cake.
    for x,col in ((15,'T'),(40,'M'),(65,'O')):
        c.rect(x-11,60,22,4,'N');c.rect(x-8,43,16,17,col);c.rect(x-8,42,16,5,'L')
    c.rect(38,32,4,10,'Y');c.rect(38,27,4,5,'O')
    d=round(2*sin(t*2*pi));poly(c,[(40,17),(33,9-d),(26,12),(26,19),(40,30),(54,19),(54,12),(47,9-d)],'R')
    c.outline();return c


def frame_particularly(f,n):
    c=Canvas();t=f/n
    # One particular painting in a gallery is examined under a spotlight.
    for x,col in ((5,'B'),(29,'G'),(53,'P')):
        c.rect(x,23,22,37,'T');c.rect(x+3,26,16,31,col)
        poly(c,[(x+3,50),(x+10,36),(x+19,50)],'L')
    d=round(2*sin(t*2*pi));poly(c,[(34,5),(46,5),(54+d,20),(26-d,20)],'Y')
    c.rect(34,3,12,5,'D');line(c,[(28,21),(28,62),(52,62),(52,21)],'O',2)
    c.outline();return c


def frame_specifically(f,n):
    c=Canvas();t=f/n
    # A precise pointer selects one exact location on a street plan.
    c.rect(5,5,70,70,'L')
    for x in (23,50):c.rect(x,5,6,70,'N')
    for y in (22,48):c.rect(5,y,70,6,'N')
    for x in (9,33,60):
        for y in (9,33,60):c.rect(x,y,10,10,'B' if (x+y)%2 else 'G')
    y=12+round(21*min(1,t*1.7));poly(c,[(33,y-8),(39,y-12),(45,y-8),(47,y),(39,y+12),(31,y)],'R');c.rect(36,y-6,7,7,'W')
    if t>.6:line(c,[(30,47),(48,47)],'O',2)
    c.outline();return c


def frame_mainly(f,n):
    c=Canvas();t=f/n
    # The main ingredient dominates a mixture: oats occupy most of the bowl.
    poly(c,[(6,40),(74,40),(66,62),(54,72),(26,72),(14,62)],'B')
    poly(c,[(8,40),(20,30),(60,30),(72,40),(60,49),(20,49)],'L')
    for x,y in ((17,38),(25,33),(34,40),(43,34),(52,39),(62,40),(29,44),(45,45)):
        c.rect(x-3,y-2,7,4,'T')
    for i in range(2):
        x=30+i*20;y=10+round(24*min(1,t*1.6));c.rect(x-3,y-3,7,7,'P')
    c.outline();return c


def frame_mostly(f,n):
    c=Canvas();t=f/n
    # Most seats on a bus are occupied; only a minority are empty.
    c.rect(9,8,62,64,'B');c.rect(14,13,52,54,'L');c.rect(35,13,10,54,'N')
    for i in range(8):
        x=18 if i%2==0 else 49;y=16+(i//2)*13;c.rect(x,y,13,10,'C')
        if i not in (2,7) and i<=int(t*12):c.rect(x+3,y+1,7,7,'E');c.rect(x+3,y+1,7,2,'H')
    c.outline();return c


def frame_generally(f,n):
    c=Canvas();t=f/n
    # A week is generally sunny, with one cloudy exception.
    for i,(x,y) in enumerate(((5,9),(28,9),(51,9),(5,42),(28,42),(51,42))):
        c.rect(x,y,22,29,'W');c.rect(x,y,22,4,'B')
        if i==4:
            poly(c,[(x+3,y+17),(x+3,y+12),(x+8,y+9),(x+14,y+12),(x+19,y+12),(x+19,y+19)],'N')
        else:
            cx=x+11;cy=y+17;c.rect(cx-4,cy-4,9,9,'Y')
            d=round(1*sin(t*2*pi));line(c,[(cx-8-d,cy),(cx-6,cy)],'O',2);line(c,[(cx+6,cy),(cx+8+d,cy)],'O',2);line(c,[(cx,cy-8),(cx,cy-6)],'O',2)
    c.outline();return c


def frame_normally(f,n):
    c=Canvas();t=f/n
    # A traffic light follows its ordinary green, amber and red sequence.
    c.rect(24,5,32,62,'D');c.rect(28,9,24,54,'K');c.rect(37,67,6,8,'N')
    active=2 if t<.4 else (1 if t<.6 else 0)
    for i,col in enumerate(('R','Y','G')):
        y=19+i*17;poly(c,[(32,y-5),(36,y-8),(44,y-8),(48,y-5),(48,y+5),(44,y+8),(36,y+8),(32,y+5)],col if i==active else 'n')
    c.outline();return c


def frame_typically(f,n):
    c=Canvas();t=f/n
    # A typical winter landscape shows bare branches and falling snow.
    c.rect(5,61,70,13,'W');c.rect(34,29,8,36,'H')
    for pts in [[(38,40),(17,26),(12,14)],[(27,32),(25,17)],[(40,45),(59,30),(66,15)],[(55,33),(53,18)],[(38,30),(38,10)]]:line(c,pts,'H',3)
    for i,(x,y) in enumerate(((9,8),(20,39),(47,7),(61,42),(72,22),(8,52),(52,53))):
        yy=5+int((y+t*18)%53);c.rect(x,yy,3,3,'C')
    c.outline();return c

EMPHASIS={
 'especially':(frame_especially,'A heart singles out one especially preferred dessert among three.'),
 'particularly':(frame_particularly,'A spotlight singles out a particular painting in a gallery.'),
 'specifically':(frame_specifically,'A precise location pin selects one exact building on a street plan.'),
 'mainly':(frame_mainly,'Oats form the main ingredient in a bowl with only a few berries.'),
 'mostly':(frame_mostly,'Most bus seats are occupied, with only a minority empty.'),
 'generally':(frame_generally,'Most days in a weather calendar are sunny, with a cloudy exception.'),
 'normally':(frame_normally,'A traffic signal follows its ordinary operating sequence.'),
 'typically':(frame_typically,'Falling snow and bare branches illustrate typical winter conditions.'),
}
