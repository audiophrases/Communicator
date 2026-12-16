"""Individual semantic scenes for spatial extent, quantity and distribution. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_everywhere(f,n):
    c=Canvas();t=f/n
    # Flowers appear across an entire garden, rather than in just one area.
    c.rect(5,5,70,70,'g');c.rect(9,9,62,62,'G')
    for i,(x,y) in enumerate(((15,15),(39,16),(62,15),(20,38),(53,38),(14,62),(39,62),(65,61))):
        if t*10>=i:
            for dx,dy in ((-4,0),(4,0),(0,-4),(0,4)):c.rect(x+dx-3,y+dy-3,7,7,'M')
            c.rect(x-2,y-2,5,5,'Y')
    c.outline();return c


def frame_abroad(f,n):
    c=Canvas();t=f/n
    # A suitcase travels from one country to another across an international boundary.
    poly(c,[(3,9),(30,9),(37,21),(32,34),(38,48),(27,70),(3,70)],'G')
    poly(c,[(53,9),(76,9),(76,70),(50,70),(44,52),(50,37),(43,25)],'T')
    for y in range(7,74,10):c.rect(40,y,2,5,'N')
    c.rect(10,14,17,11,'B');c.rect(10,18,17,4,'W');c.rect(10,25,2,15,'D')
    c.rect(55,14,17,11,'R');c.rect(55,17,17,5,'Y');c.rect(55,25,2,15,'D')
    x=12+round(43*min(1,t*1.6));c.rect(x,44,16,19,'P');c.rect(x+3,40,10,5,'p');c.rect(x+3,48,3,11,'Y');c.rect(x+10,48,3,11,'Y')
    c.outline();return c


def frame_round(f,n):
    c=Canvas();t=f/n
    # A round wheel rotates, retaining its circular shape in every frame.
    x=y=40
    poly(c,[(x+round(32*cos(i*pi/16)),y+round(32*sin(i*pi/16))) for i in range(32)],'D')
    poly(c,[(x+round(24*cos(i*pi/16)),y+round(24*sin(i*pi/16))) for i in range(32)],'N')
    for i in range(6):
        a=i*pi/3+t*2*pi;line(c,[(40,40),(40+round(23*cos(a)),40+round(23*sin(a)))],'B',4)
    c.rect(35,35,11,11,'C');c.outline();return c


def frame_throughout(f,n):
    c=Canvas();t=f/n
    # A continuous coloured trail runs throughout a whole corridor, from one end to the other.
    c.rect(8,7,64,66,'T');c.rect(14,12,52,56,'L')
    for y in (16,33,50):c.rect(8,y,13,10,'B');c.rect(59,y,13,10,'B')
    pts=[(39,66),(33,56),(45,44),(33,32),(45,20),(39,13)]
    for i in range(min(5,int(t*7))):line(c,pts[i:i+2],'G',5)
    c.rect(35,63,9,7,'O');c.rect(35,8,9,7,'Y')
    c.outline();return c


def frame_several(f,n):
    c=Canvas();t=f/n
    # Several distinct books accumulate on a shelf.
    c.rect(5,65,70,8,'T')
    for i,col in enumerate(('R','B','G','P','O')):
        x=8+i*13;y=22+(i%3)*7
        if i<=int(t*6):
            c.rect(x,y,11,65-y,col);c.rect(x+2,y+5,7,4,'W');c.rect(x+2,57,7,3,'N')
    c.outline();return c


def frame_plenty(f,n):
    c=Canvas();t=f/n
    # A fruit basket is filled generously, with extra fruit left over beside it.
    for i,(x,y) in enumerate(((19,38),(32,36),(45,38),(58,37),(26,26),(40,25),(54,25),(39,15),(67,62),(70,49))):
        if i<=int(t*12):
            poly(c,[(x-7,y),(x-4,y-6),(x+3,y-6),(x+7,y),(x+4,y+7),(x-4,y+7)],'R' if i%2 else 'O');c.rect(x,y-8,3,4,'G')
    poly(c,[(7,44),(64,44),(57,70),(14,70)],'T');c.rect(5,41,61,6,'H')
    for y in (52,61):line(c,[(12,y),(59,y)],'H',2)
    for x in range(19,59,9):line(c,[(x,47),(x,68)],'t',2)
    c.outline();return c


def frame_none(f,n):
    c=Canvas();t=f/n
    # All three objects are removed until an empty tray remains.
    poly(c,[(6,43),(65,43),(74,56),(66,69),(14,69),(5,56)],'N');c.rect(12,48,54,13,'W')
    for i,col in enumerate(('R','G','B')):
        x=22+i*18;p=max(0,min(1,t*4-i));y=51-round(44*p)
        if p<.85:c.rect(x-6,y-6,13,13,col)
    if t>.7:
        line(c,[(33,19),(47,33)],'R',4);line(c,[(47,19),(33,33)],'R',4)
    c.outline();return c


def frame_least(f,n):
    c=Canvas();t=f/n
    # Three jars contain differing amounts; the smallest quantity is selected.
    for x,h in ((7,35),(30,22),(53,8)):
        c.rect(x,17,20,48,'C');c.rect(x+3,21,14,40,'W');c.rect(x+3,61-h,14,h,'B');c.rect(x,13,20,5,'N')
    d=round(2*sin(t*2*pi));poly(c,[(57,4+d),(69,4+d),(69,8+d),(74,8+d),(63,16+d),(52,8+d),(57,8+d)],'O')
    c.outline();return c

SPATIAL_EXTENT={
 'everywhere':(frame_everywhere,'Flowers appear throughout every area of a garden.'),
 'abroad':(frame_abroad,'A suitcase crosses the boundary between two countries.'),
 'round':(frame_round,'A rotating circular wheel retains its round shape.'),
 'throughout':(frame_throughout,'A continuous trail extends throughout the full length of a corridor.'),
 'several':(frame_several,'Several distinct books accumulate on a shelf.'),
 'plenty':(frame_plenty,'A generously filled fruit basket has additional fruit left over.'),
 'none':(frame_none,'Every object is removed from a tray, leaving none.'),
 'least':(frame_least,'The jar containing the least liquid is singled out.'),
}
