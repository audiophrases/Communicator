"""Individually authored arithmetic and fractional concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_half(f,n):
    c=Canvas();t=f/n
    # A sliced orange separates into two equal semicircles; one half is highlighted.
    d=round(8*min(1,t*1.35))
    for sign in (-1,1):
        x=40+sign*d;y=42;r=25;pts=[(x,y-25)]
        for i in range(25):
            a=-pi/2+i*pi/24;pts.append((x+sign*round(r*cos(a)),y+round(r*sin(a))))
        poly(c,pts,'O');r=21;pts=[(x,y-21)]
        for i in range(25):
            a=-pi/2+i*pi/24;pts.append((x+sign*round(r*cos(a)),y+round(r*sin(a))))
        poly(c,pts,'Y' if sign==-1 else 'L')
        for a in (-pi/3,0,pi/3):line(c,[(x,y),(x+sign*round(20*cos(a)),y+round(20*sin(a)))],'W',2)
    c.rect(8,70,30,4,'G');c.outline();return c


def frame_quarter(f,n):
    c=Canvas();t=f/n
    # One quarter of a round pie separates from the remaining three quarters.
    cx=37;cy=43;r=26;d=round(7*min(1,t*1.35))
    for j in range(4):
        a0=-pi/2+j*pi/2;dx=d if j==0 else 0;dy=-d if j==0 else 0;pts=[(cx+dx,cy+dy)]
        for i in range(25):
            a=a0+i*pi/48;pts.append((cx+dx+round(r*cos(a)),cy+dy+round(r*sin(a))))
        poly(c,pts,'T');pts=[(cx+dx,cy+dy)]
        for i in range(25):
            a=a0+i*pi/48;pts.append((cx+dx+round(22*cos(a)),cy+dy+round(22*sin(a))))
        poly(c,pts,'Y' if j==0 else 'O');a=a0+pi/4;c.rect(cx+dx+round(14*cos(a))-2,cy+dy+round(14*sin(a))-2,5,5,'R')
    line(c,[(38,43),(38,17)],'W',1);line(c,[(11,43),(63,43)],'W',1);line(c,[(37,43),(37,69)],'W',1);c.outline();return c


def frame_double(f,n):
    c=Canvas();t=f/n
    # A single group of three building blocks becomes two identical groups.
    c.rect(5,16,30,51,'L');c.rect(45,16,30,51,'L')
    for x,y,col in ((10,42,'B'),(22,42,'R'),(16,30,'G')):c.rect(x,y,11,11,col);c.rect(x+2,y+2,7,2,'W')
    for i,(x,y,col) in enumerate(((50,47,'B'),(62,47,'R'),(56,35,'G'),(50,32,'B'),(62,32,'R'),(56,20,'G'))):
        if i<3 or t>.25+(i-3)*.13:c.rect(x,y,11,11,col);c.rect(x+2,y+2,7,2,'W')
    poly(c,[(30,35),(42,35),(42,30),(50,40),(42,50),(42,45),(30,45)],'O');digit(c,17,68,3,'D',1);digit(c,57,68,6,'D',1);c.outline();return c


def frame_plus(f,n):
    c=Canvas();t=f/n
    # Two apples plus one apple form a group of three.
    for x,y in ((13,21),(29,21),(65,21),(21,59),(40,59),(59,59)):
        poly(c,[(x-7,y),(x-5,y-6),(x,y-4),(x+5,y-6),(x+7,y),(x+5,y+7),(x-5,y+7)],'R');line(c,[(x,y-4),(x+1,y-10)],'H',2);c.rect(x-4,y-2,3,3,'L')
    c.rect(43,13,4,16,'D');c.rect(37,19,16,4,'D');c.rect(30,36,20,3,'D');c.rect(30,42,20,3,'D');d=round(2*sin(t*2*pi));c.rect(34,71+d,12,3,'Y');c.outline();return c


def frame_divide(f,n):
    c=Canvas();t=f/n
    # Six counters are distributed into two containers of three counters each.
    c.rect(6,43,32,28,'C');c.rect(42,43,32,28,'C');c.rect(9,46,26,22,'W');c.rect(45,46,26,22,'W');c.rect(33,8,14,3,'D');c.rect(39,3,3,3,'D');c.rect(39,13,3,3,'D')
    u=min(1,t*1.4)
    for i in range(6):
        sx=14+i*10;sy=27;tx=14+(i%3)*8+(36 if i>=3 else 0);ty=58;x=round(sx+(tx-sx)*u);y=round(sy+(ty-sy)*u);c.rect(x-3,y-3,7,7,'O');c.rect(x-2,y-2,2,2,'Y')
    c.outline();return c


def frame_equal(f,n):
    c=Canvas();t=f/n
    # A balanced scale holds equal sets of three objects.
    c.rect(37,32,6,36,'N');c.rect(22,68,36,5,'D');c.rect(10,32,60,4,'H');
    for x in (20,60):
        line(c,[(x,34),(x-13,55),(x+13,55),(x,34)],'D',1);c.rect(x-14,55,28,5,'N')
        for i in range(3):c.rect(x-11+i*8,46,6,9,'B')
    c.rect(30,8,20,4,'G');c.rect(30,17,20,4,'G');d=round(2*sin(t*2*pi));c.rect(39,24+d,3,5,'Y');c.outline();return c


def frame_equally(f,n):
    c=Canvas();t=f/n
    # Each recipient receives the same number of items from a shared supply.
    for x,col in ((16,'P'),(40,'B'),(64,'G')):
        c.rect(x-6,9,12,13,'S');c.rect(x-6,9,12,4,'H');c.rect(x-9,22,18,16,col);c.rect(x-10,52,20,20,'N')
        for i in range(2):
            u=min(1,max(0,t*2-i*.6));xx=x-5+i*10;y=40+round(20*u);c.rect(xx-3,y,7,7,'Y');c.rect(xx-2,y+1,2,2,'W')
    c.outline();return c


def frame_total(f,n):
    c=Canvas();t=f/n
    # Separate groups of two and three counters contribute to a five-item total.
    for i in range(2):c.rect(10+i*13,14,10,10,'B')
    for i in range(3):c.rect(42+i*10,14,8,10,'G')
    line(c,[(17,28),(17,36),(40,36),(63,36),(63,28)],'N',2);line(c,[(40,36),(40,45)],'N',2);c.rect(7,46,66,27,'L');k=min(4,int(t*5))
    for i in range(5):c.rect(11+i*12,52,9,9,'B' if i<2 else 'G');
    c.rect(11+k*12,63,9,3,'Y');digit(c,37,65,5,'D',2);c.outline();return c

NUMBERS_ARITHMETIC={
 'half':(frame_half,'An orange separates into two equal halves, with one half highlighted.'),
 'quarter':(frame_quarter,'One of four equal pie slices separates from the other three.'),
 'double':(frame_double,'A group of three building blocks becomes two identical groups, making six.'),
 'plus':(frame_plus,'Two apples plus one apple equal three apples.'),
 'divide':(frame_divide,'Six counters are distributed between two containers, three in each.'),
 'equal':(frame_equal,'A balanced scale holds matching sets of three objects.'),
 'equally':(frame_equally,'Three recipients each receive two identical items.'),
 'total':(frame_total,'Two groups containing two and three counters combine into a total of five.'),
}
