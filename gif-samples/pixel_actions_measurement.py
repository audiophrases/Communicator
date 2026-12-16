"""Counting, measuring length and weighing, each with a distinct instrument or procedure."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_commerce import apple

DIGITS={1:['010','110','010','010','111'],2:['111','001','111','100','111'],3:['111','001','111','001','111']}

def digit(c,x,y,v,col='K',scale=3):
    for j,row in enumerate(DIGITS[v]):
        for i,k in enumerate(row):
            if k=='1':c.rect(x+i*scale,y+j*scale,scale,scale,col)


def frame_count(f,n):
    t=f/n;c=Canvas()
    count=min(3,1+int(t*3.4))
    for i,x in enumerate((15,40,65)):
        apple(c,x,48)
        if i<count:digit(c,x-4,9,i+1,'G')
    x=(15,40,65)[count-1]
    line(c,[(x+6,75),(x,65),(x,58)],'S',6)
    c.outline();return c


def frame_measure(f,n):
    t=f/n;c=Canvas()
    # Pencil provides a fixed object whose length is compared with ruler markings.
    poly(c,[(10,30),(19,23),(65,23),(71,27),(65,33),(19,33)],'Y')
    poly(c,[(10,30),(19,23),(19,33)],'E');c.rect(9,28,5,4,'K');c.rect(62,23,9,10,'P')
    p=progress(t,.08,.68);x=round(4+5*p);y=round(58-19*p)
    c.rect(x,y,62,18,'T');c.rect(x+2,y+2,58,14,'Y')
    for i in range(12):c.rect(x+3+i*5,y+2,1,7 if i%2==0 else 4,'K')
    if t>.7:
        line(c,[(10,12),(70,12)],'B',2)
        poly(c,[(9,12),(17,7),(17,17)],'B');poly(c,[(71,12),(63,7),(63,17)],'B')
    c.outline();return c


def frame_weigh(f,n):
    t=f/n;c=Canvas()
    c.rect(12,46,56,28,'N');c.rect(16,49,48,21,'n');c.rect(23,54,34,11,'C')
    c.rect(8,41,64,7,'n');c.rect(11,42,58,3,'W')
    p=progress(t,.08,.64);y=round(15+17*p)
    apple(c,40,y)
    if t<.64:
        line(c,[(69,5),(56,y-6),(44,y-3)],'S',6)
        c.rect(28,59,24,2,'W')
    else:
        digit(c,28,55,2,'K',2);digit(c,39,55,3,'K',2)
        c.rect(36,62,2,2,'K')
        line(c,[(59,19),(64,24),(73,13)],'G',3)
    c.outline();return c


ACTION_MEASUREMENT={
 'count':(frame_count,'A pointing finger identifies three apples one by one while their numbers appear in sequence.'),
 'measure':(frame_measure,'A marked ruler is aligned with a pencil to establish its length.'),
 'weigh':(frame_weigh,'An apple is placed on a digital scale, causing a weight reading to appear.'),
}
