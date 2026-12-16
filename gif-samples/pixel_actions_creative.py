"""Creative actions: constructing, drawing and painting with visible results."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress


def brick(c,x,y):
    c.rect(x,y,21,10,'R');c.rect(x+2,y+2,17,2,'O');c.rect(x+2,y+7,17,2,'r')


def frame_build(f,n):
    t=f/n;c=Canvas()
    c.rect(6,72,68,4,'n')
    for x in (9,32,55):brick(c,x,61)
    for x in (20,43):brick(c,x,49)
    p=progress(t,.08,.42);q=progress(t,.52,.86)
    x=round(8+12*p);y=round(14+23*p)
    brick(c,x,y)
    if t<.44:line(c,[(3,9),(x+8,y-5),(x+10,y)],'S',6)
    xx=round(55-12*q);yy=round(14+23*q)
    brick(c,xx,yy)
    if .45<t<.88:line(c,[(76,8),(xx+14,yy-5),(xx+11,yy)],'E',6)
    c.outline();return c


def frame_draw(f,n):
    t=f/n;c=Canvas()
    c.rect(7,7,56,66,'W');c.rect(10,10,50,60,'N');c.rect(12,12,46,56,'W')
    points=[(20,37),(34,22),(49,37),(45,37),(45,57),(24,57),(24,37),(20,37),(24,37),(45,37),(34,37),(34,57)]
    p=progress(t,.06,.87)*(len(points)-1);i=min(len(points)-2,int(p));u=p-i
    a,b=points[i],points[i+1];x=round(a[0]+(b[0]-a[0])*u);y=round(a[1]+(b[1]-a[1])*u)
    if i>0:line(c,points[:i+1],'K',2)
    line(c,[points[i],(x,y)],'K',2)
    # Pencil point stays attached to the growing outline.
    poly(c,[(x,y),(x+2,y-9),(x+17,y-24),(x+22,y-19),(x+7,y-4)],'Y')
    poly(c,[(x,y),(x+2,y-9),(x+7,y-4)],'S');c.rect(x,y-1,2,2,'K')
    line(c,[(x+14,y-14),(min(76,x+26),y-6),(76,y+4)],'E',8)
    c.outline();return c


def frame_paint(f,n):
    t=f/n;c=Canvas()
    c.rect(5,5,51,59,'T');c.rect(9,9,43,51,'W')
    c.rect(22,28,21,27,'N');poly(c,[(15,29),(32,13),(49,29)],'n')
    p=progress(t,.08,.75);yy=round(29+24*p)
    c.rect(23,29,19,max(1,yy-28),'C')
    c.rect(29,43,7,12,'b')
    # Broad loaded brush fills the house wall with colour.
    y=yy if t<.78 else 55;x=round(31+5*progress(t,.08,.75))
    c.rect(x-9,y-5,18,8,'B');c.rect(x-9,y+3,18,5,'n')
    line(c,[(x,y+8),(min(72,x+26),min(72,y+23))],'T',6)
    c.rect(60,12,15,19,'B');c.rect(58,10,19,4,'n');c.rect(62,15,11,5,'C')
    if t>.78:line(c,[(59,40),(64,45),(75,34)],'G',3)
    c.outline();return c


ACTION_CREATIVE={
 'build':(frame_build,'Hands add individual bricks to a growing wall.'),
 'draw':(frame_draw,'A pencil progressively draws the outline of a house.'),
 'paint':(frame_paint,'A broad brush applies blue paint to a picture beside a paint pot.'),
}
