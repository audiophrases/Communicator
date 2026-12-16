"""Searching, finding and hiding: observable differences in object visibility."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def key(c,x,y):
    poly(c,[(x,y),(x+8,y),(x+11,y+3),(x+11,y+11),(x+8,y+14),(x,y+14),(x-3,y+11),(x-3,y+3)],'Y')
    c.rect(x+1,y+4,6,6,'t');c.rect(x+10,y+5,18,5,'Y');c.rect(x+22,y+10,5,6,'O');c.rect(x+15,y+10,4,4,'Y')


def magnifier(c,x,y):
    poly(c,[(x-9,y-14),(x+9,y-14),(x+14,y-9),(x+14,y+9),(x+9,y+14),(x-9,y+14),(x-14,y+9),(x-14,y-9)],'n')
    poly(c,[(x-7,y-10),(x+7,y-10),(x+10,y-7),(x+10,y+7),(x+7,y+10),(x-7,y+10),(x-10,y+7),(x-10,y-7)],'C')
    line(c,[(x-7,y-3),(x-7,y-7),(x-2,y-7)],'W',2)
    line(c,[(x+11,y+11),(x+24,y+24)],'T',7)


def frame_search(f,n):
    t=f/n;c=Canvas()
    for x in (4,29,54):
        c.rect(x,36,22,22,'T');c.rect(x+2,38,18,4,'E');c.rect(x+9,36,4,22,'Y')
    p=progress(t,.05,.87);x=round(17+34*p);y=round(38+4*sin(p*4*pi))
    magnifier(c,x,y)
    c.rect(37,6,11,4,'O');c.rect(45,10,4,8,'O');c.rect(39,16,10,4,'O');c.rect(39,20,4,6,'O');c.rect(39,29,4,4,'O')
    c.outline();return c


def frame_find(f,n):
    t=f/n;c=Canvas()
    c.rect(7,40,66,8,'T');c.rect(12,48,5,25,'t');c.rect(63,48,5,25,'t')
    key(c,26,48)
    p=progress(t,.12,.72);y=round(42-34*p)
    poly(c,[(16,y),(61,y),(66,y+24),(59,y+28),(17,y+28),(10,y+24)],'P')
    c.rect(19,y+3,39,4,'p')
    if t<.72:line(c,[(75,5),(62,max(4,y-4)),(42,y+2)],'S',6)
    else:
        line(c,[(59,57),(64,62),(74,51)],'G',4)
        line(c,[(21,54),(17,50)],'O',2)
        line(c,[(25,64),(21,68)],'O',2)
    c.outline();return c


def frame_hide(f,n):
    t=f/n;c=Canvas()
    # Cover a visible key with an opaque upturned container.
    key(c,26,56)
    c.rect(7,72,66,4,'n')
    p=progress(t,.08,.72);y=round(12+35*p)
    poly(c,[(19,y+25),(23,y),(57,y),(61,y+25)],'B')
    c.rect(25,y+3,29,4,'C');c.rect(19,y+22,43,5,'b')
    if t<.72:line(c,[(72,5),(61,y-5),(41,y+1)],'S',6)
    else:
        # Closed-eye symbol indicates the key is no longer visible.
        line(c,[(25,27),(32,32),(40,34),(48,32),(55,27)],'n',3)
        for xx in (31,40,49):line(c,[(xx,32),(xx,37)],'n',2)
    c.outline();return c


ACTION_DISCOVERY={
 'search':(frame_search,'A magnifying glass scans a row of closed boxes, with a question mark indicating an unresolved search.'),
 'find':(frame_find,'A covering cloth is lifted to reveal a previously concealed key, followed by a confirmation mark.'),
 'hide':(frame_hide,'A visible key is covered with an opaque container so that it can no longer be seen.'),
}
