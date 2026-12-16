"""Individual quantity and degree concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_a_little(f,n):
    c=Canvas();t=f/n
    # A small amount of liquid remains in a large transparent measuring jug.
    poly(c,[(13,9),(56,9),(56,17),(64,22),(59,66),(18,66)],'N');poly(c,[(17,13),(52,13),(52,19),(59,24),(55,62),(22,62)],'W');line(c,[(60,29),(73,29),(73,49),(58,49)],'N',4)
    d=round(sin(t*2*pi));poly(c,[(21,55),(55,55+d),(55,62),(22,62)],'B');line(c,[(23,55),(54,55+d)],'C',2)
    for y in range(20,59,9):c.rect(47,y,8,2,'D')
    line(c,[(8,54),(8,63)],'O',2);line(c,[(8,54),(17,54)],'O',2);line(c,[(8,63),(17,63)],'O',2);c.outline();return c


def frame_all(f,n):
    c=Canvas();t=f/n
    # Every item in a complete group is selected, with no exceptions.
    c.rect(6,7,68,66,'L')
    for i in range(9):
        x=17+(i%3)*23;y=18+(i//3)*21;c.rect(x-8,y-7,16,16,'N');c.rect(x-6,y-5,12,12,'W')
        if t>=i*.065:line(c,[(x-5,y),(x-1,y+4),(x+6,y-4)],'G',3)
    d=round(sin(t*2*pi));line(c,[(7+d,8),(73-d,8),(73-d,72),(7+d,72),(7+d,8)],'O',2);c.outline();return c


def frame_many(f,n):
    c=Canvas();t=f/n
    # A substantial collection of books fills several shelves.
    c.rect(5,6,70,68,'H')
    for row in range(3):
        y=9+row*21
        for i in range(9):
            x=8+i*7;h=12+(i*3+row)%6;c.rect(x,y+18-h,6,h,('R','B','G','Y','P','C')[i%6]);c.rect(x+1,y+21-h,4,2,'W')
        c.rect(5,y+18,70,3,'T')
    x=8+min(8,int(t*9))*7;c.rect(x,5,6,2,'O');c.outline();return c


def frame_some(f,n):
    c=Canvas();t=f/n
    # A selected subset of apples is separated from a larger group.
    for i in range(6):
        x=13+(i%3)*26;y=16+(i//3)*38;d=round(2*sin(t*2*pi)) if i in (0,3) else 0
        poly(c,[(x,y+d),(x-7,y-4+d),(x-11,y+d),(x-11,y+10+d),(x-5,y+16+d),(x+5,y+16+d),(x+11,y+10+d),(x+11,y+d),(x+7,y-4+d)],'R');c.rect(x-1,y-9+d,3,7,'H');c.rect(x+2,y-8+d,6,4,'G');c.rect(x-6,y+2+d,3,5,'M')
    line(c,[(2,3),(25,3),(25,74),(2,74),(2,3)],'O',2);c.outline();return c


def frame_less(f,n):
    c=Canvas();t=f/n
    # A balance contrasts smaller and larger quantities of the same liquid.
    for x,h in ((8,13),(44,37)):
        c.rect(x,8,28,58,'N');c.rect(x+3,11,22,52,'W');c.rect(x+4,62-h,20,h,'B');c.rect(x+4,62-h,20,2,'C');c.rect(x+7,15,2,43,'L')
        for y in range(18,60,10):c.rect(x+19,y,6,2,'D')
    d=round(2*sin(t*2*pi));poly(c,[(22,76+d),(13,68+d),(31,68+d)],'O');c.outline();return c


def frame_too(f,n):
    c=Canvas();t=f/n
    # Water exceeds a cup's capacity and spills visibly over its rim.
    poly(c,[(13,22),(59,22),(54,67),(18,67)],'N');poly(c,[(17,26),(55,26),(50,63),(22,63)],'W');line(c,[(60,31),(70,31),(73,42),(70,50),(56,50)],'N',5);poly(c,[(17,27),(55,27),(50,63),(22,63)],'B');c.rect(17,25,38,4,'C')
    line(c,[(35,5),(35,22)],'C',5)
    for i in range(3):y=30+round((t*30+i*12)%40);x=58+round((y-30)/10);c.rect(x,y,3,5,'B')
    c.rect(52,70,22,4,'C');line(c,[(9,12),(9,20)],'R',3);c.rect(8,24,3,3,'R');c.outline();return c


def frame_only(f,n):
    c=Canvas();t=f/n
    # Only one key is permitted through a clearly marked selection gate.
    for i,y in enumerate((16,38,60)):
        col='Y' if i==1 else 'N';x=17
        poly(c,[(x-8,y),(x-5,y-7),(x+4,y-7),(x+8,y),(x+4,y+7),(x-5,y+7)],col);c.rect(x-2,y-2,5,5,'W');c.rect(x+7,y-2,17,5,col);c.rect(x+20,y+2,4,5,col)
        if i!=1:line(c,[(43,y-5),(53,y+5)],'R',2);line(c,[(53,y-5),(43,y+5)],'R',2)
    d=round(4*sin(t*pi));line(c,[(44,38),(61+d,38)],'G',3);poly(c,[(58+d,32),(69+d,38),(58+d,44)],'G');c.outline();return c


def frame_quite(f,n):
    c=Canvas();t=f/n
    # A moderately high setting, distinctly above the midpoint but below maximum.
    c.rect(6,26,68,28,'D');c.rect(10,30,60,20,'W')
    for i in range(5):c.rect(12+i*11,33,9,14,'G' if i<3 else 'N')
    c.rect(45,33,4,14,'Y');d=round(2*sin(t*2*pi));poly(c,[(47,22+d),(40,12+d),(54,12+d)],'O');c.rect(11,58,3,6,'N');c.rect(39,58,3,6,'N');c.rect(67,58,3,6,'N');c.outline();return c

DAILY_QUANTITY={
 'a little':(frame_a_little,'A small quantity of liquid remains at the bottom of a large measuring jug.'),
 'all':(frame_all,'Every item in a group is selected without exception.'),
 'many':(frame_many,'A substantial collection of books fills several shelves.'),
 'some':(frame_some,'A subset of apples is highlighted within a larger collection.'),
 'less':(frame_less,'Two identical glasses contain unequal quantities; the smaller amount is highlighted.'),
 'too':(frame_too,'A cup receives an excessive amount of water and overflows.'),
 'only':(frame_only,'One key is accepted while the other choices are excluded.'),
 'quite':(frame_quite,'A degree indicator shows a moderately high setting below maximum.'),
}
