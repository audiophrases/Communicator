"""Individually authored adverbs of manner, using distinct actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_carefully(f,n):
    c=Canvas();t=f/n
    # Two hands gently lower a fragile egg into a padded carton.
    c.rect(8,62,64,10,'T');poly(c,[(9,52),(20,46),(60,46),(71,52),(66,65),(14,65)],'L')
    for x in (20,40,60):c.rect(x-7,54,14,9,'t')
    y=19+round(22*min(1,t*1.6))
    poly(c,[(34,y),(46,y),(52,y+10),(53,y+19),(47,y+26),(33,y+26),(27,y+19),(28,y+10)],'W')
    c.rect(36,y+5,5,10,'L')
    poly(c,[(5,y+5),(16,y+5),(28,y+15),(34,y+19),(30,y+24),(19,y+22),(5,y+17)],'S')
    poly(c,[(75,y+5),(64,y+5),(52,y+15),(46,y+19),(50,y+24),(61,y+22),(75,y+17)],'E')
    c.outline();return c


def frame_easily(f,n):
    c=Canvas();t=f/n
    # A small hand lifts a very light feather effortlessly.
    d=round(13*min(1,t*1.7));y=43-d
    poly(c,[(12,y+23),(23,y+15),(31,y+16),(36,y+8),(41,y+8),(44,y+12),(53,y+9),(59,y+13),(53,y+22),(40,y+31),(12,y+31)],'S')
    c.rect(5,y+23,12,10,'B')
    poly(c,[(40,y+8),(34,y-5),(38,y-17),(50,y-25),(65,y-28),(63,y-15),(54,y-3)],'W')
    line(c,[(39,y+12),(59,y-23)],'N',2)
    for k in range(3):line(c,[(44+k*4,y-2-k*6),(39+k*3,y-9-k*5)],'C',2)
    line(c,[(69,51),(69,29)],'G',3);poly(c,[(63,34),(69,22),(75,34)],'G')
    c.outline();return c


def frame_badly(f,n):
    c=Canvas();t=f/n
    # An attempt to paint a straight fence produces uneven paint and drips.
    for x in range(9,65,13):
        poly(c,[(x,21),(x+5,14),(x+11,21),(x+11,69),(x,69)],'T')
    c.rect(5,36,70,6,'H');c.rect(5,58,70,6,'H')
    for i,x in enumerate(range(9,65,13)):
        h=10+i*3 if i%2 else 20-i*2
        c.rect(x,22,11,h,'B');c.rect(x+3,22+h,4,5+round(6*t),'B')
    x=18+round(35*t);line(c,[(x+6,10),(x,30)],'H',4);c.rect(x-4,27,9,10,'B')
    line(c,[(62,5),(75,18)],'R',3);line(c,[(75,5),(62,18)],'R',3)
    c.outline();return c


def frame_quickly(f,n):
    c=Canvas();t=f/n
    # A fast train crosses the scene in a short interval, leaving motion trails.
    c.rect(4,64,72,5,'D');c.rect(4,71,72,3,'N')
    x=-22+round(53*min(1,t*1.8))
    poly(c,[(x,29),(x+35,29),(x+50,41),(x+50,59),(x,59)],'B')
    c.rect(x+5,33,12,13,'C');c.rect(x+21,33,12,13,'C');poly(c,[(x+37,33),(x+46,41),(x+37,41)],'W')
    c.rect(x+5,58,9,6,'K');c.rect(x+35,58,9,6,'K')
    for i in range(3):
        xx=max(3,x-16-i*4);line(c,[(xx,35+i*8),(max(4,x-3),35+i*8)],'O',2)
    c.outline();return c


def frame_slowly(f,n):
    c=Canvas();t=f/n
    # A snail advances a short distance across a leaf.
    poly(c,[(5,65),(21,54),(54,50),(75,63),(57,73),(18,73)],'G');line(c,[(11,66),(68,63)],'g',2)
    x=22+round(10*t);y=44
    poly(c,[(x-18,y+13),(x+13,y+13),(x+19,y+1),(x+27,y+1),(x+32,y+8),(x+32,y+16),(x-18,y+16)],'Y')
    poly(c,[(x+round(17*cos(i*pi/12)),y+round(17*sin(i*pi/12))) for i in range(24)],'T')
    line(c,[(x+10,y-7),(x-3,y-11),(x-10,y-3),(x-5,y+7),(x+5,y+6),(x+5,y-2),(x,y-4)],'H',3)
    d=round(2*sin(t*2*pi));line(c,[(x+22,y+2),(x+19,y-9+d)],'y',2);line(c,[(x+28,y+3),(x+32,y-8+d)],'y',2)
    c.rect(x+17,y-11+d,4,4,'K');c.rect(x+30,y-10+d,4,4,'K')
    c.outline();return c


def frame_loudly(f,n):
    c=Canvas();t=f/n
    # A person projects their voice; strong waves spread across the scene.
    poly(c,[(9,17),(25,12),(39,19),(45,30),(40,35),(47,41),(40,45),(38,55),(23,59),(23,74),(7,74),(7,48)],'S')
    poly(c,[(9,17),(25,12),(39,19),(41,26),(26,23),(17,31),(7,31)],'H');c.rect(33,28,5,4,'K')
    c.rect(37,40,8,7,'K');c.rect(38,40,5,2,'W');c.rect(5,66,23,9,'B')
    for i in range(3):
        d=round(3*sin(t*2*pi-i));x=49+i*9+d;r=8+i*7
        line(c,[(x,40-r),(x+5,40-r//2),(x+7,40),(x+5,40+r//2),(x,40+r)],'R' if i==2 else 'O',3)
    c.outline();return c


def frame_quietly(f,n):
    c=Canvas();t=f/n
    # A person whispers softly near a sleeping baby, using only small sound waves.
    poly(c,[(5,15),(24,10),(36,17),(39,29),(34,35),(40,39),(33,44),(31,53),(20,55),(20,72),(5,72)],'E')
    c.rect(7,14,24,7,'h');c.rect(26,27,4,3,'K');c.rect(31,38,5,3,'K')
    line(c,[(18,64),(30,45),(33,33)],'E',5)
    poly(c,[(44,53),(51,45),(64,45),(74,55),(70,68),(45,68)],'C');c.rect(50,41,17,13,'S');c.rect(50,41,17,4,'H');line(c,[(53,48),(57,49),(61,48)],'K',1)
    d=round(2*sin(t*2*pi));line(c,[(41+d,31),(44+d,33),(41+d,35)],'N',2)
    c.outline();return c


def frame_happily(f,n):
    c=Canvas();t=f/n
    # A joyful person skips along while holding a flower.
    x=33+round(5*sin(t*2*pi));y=12-round(4*abs(sin(t*4*pi)))
    poly(c,[(x-11,y),(x+11,y),(x+16,y+8),(x+14,y+23),(x+7,y+28),(x-8,y+28),(x-15,y+20),(x-15,y+8)],'S')
    c.rect(x-12,y,24,6,'A');c.rect(x-7,y+12,4,4,'K');c.rect(x+5,y+12,4,4,'K');line(c,[(x-8,y+20),(x,y+24),(x+8,y+20)],'K',2)
    c.rect(x-12,y+28,24,22,'P');d=round(7*sin(t*4*pi))
    line(c,[(x-7,y+50),(x-12+d,y+64)],'D',6);line(c,[(x+7,y+50),(x+12-d,y+64)],'D',6)
    line(c,[(x-10,y+30),(x-22,y+39)],'S',5);line(c,[(x+10,y+30),(x+24,y+20)],'S',5)
    line(c,[(x+24,y+24),(x+24,y+7)],'G',2);c.rect(x+19,y+3,11,8,'M');c.rect(x+23,y+5,4,4,'Y')
    c.outline();return c

MANNER={
 'carefully':(frame_carefully,'Two hands gently lower a fragile egg into a padded carton.'),
 'easily':(frame_easily,'A small hand effortlessly raises a lightweight feather.'),
 'badly':(frame_badly,'A fence is painted unevenly, with obvious drips and missed areas.'),
 'quickly':(frame_quickly,'A train crosses the scene rapidly with horizontal motion trails.'),
 'slowly':(frame_slowly,'A snail advances a short distance across a leaf.'),
 'loudly':(frame_loudly,'A person projects their voice with large expanding sound waves.'),
 'quietly':(frame_quietly,'A person whispers softly near a sleeping baby.'),
 'happily':(frame_happily,'A smiling person skips joyfully while holding a flower.'),
}
