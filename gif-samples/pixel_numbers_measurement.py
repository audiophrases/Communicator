"""Individual measurement, proportion and precision concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_amount(f,n):
    c=Canvas();t=f/n
    # A graduated measuring jug shows the amount of liquid it contains.
    poly(c,[(15,12),(54,12),(50,70),(21,70)],'C');poly(c,[(19,15),(50,15),(46,66),(25,66)],'W');line(c,[(53,22),(66,22),(70,31),(67,49),(51,53)],'N',4);y=54-round(21*min(1,t*1.35));poly(c,[(21,y),(48,y),(46,66),(25,66)],'B')
    for i in range(5):c.rect(23,23+i*9,8 if i%2==0 else 5,2,'D')
    c.rect(8,y,10,3,'O');c.outline();return c


def frame_quantity(f,n):
    c=Canvas();t=f/n
    # A collection of eight cartons is counted as a discrete quantity.
    c.rect(5,12,70,60,'L');k=min(7,int(t*8))
    for i in range(8):
        x=9+i%4*17;y=20+i//4*25;poly(c,[(x,y+5),(x+6,y),(x+13,y+4),(x+13,y+20),(x,y+20)],'B');poly(c,[(x,y+5),(x+6,y),(x+13,y+4),(x+7,y+9)],'C');c.rect(x+3,y+11,7,5,'W')
        if i==k:c.rect(x,y+21,13,3,'Y')
    c.outline();return c


def frame_unit(f,n):
    c=Canvas();t=f/n
    # One standard cube is extracted from a row of identical measuring units.
    for i in range(4):
        x=7+i*18;y=43-(round(14*sin(t*pi)) if i==1 else 0);poly(c,[(x,y),(x+7,y-5),(x+16,y),(x+9,y+5)],'C');poly(c,[(x,y),(x+9,y+5),(x+9,y+19),(x,y+14)],'B');poly(c,[(x+9,y+5),(x+16,y),(x+16,y+14),(x+9,y+19)],'b')
    digit(c,23,9,1,'D',4);line(c,[(25,66),(25,71),(41,71),(41,66)],'O',2);c.outline();return c


def frame_length(f,n):
    c=Canvas();t=f/n
    # The two ends of a pencil are aligned with a measuring ruler.
    c.rect(8,48,64,18,'T');c.rect(8,48,64,3,'L')
    for i in range(13):x=10+i*5;c.rect(x,51,1,9 if i%2==0 else 5,'D')
    poly(c,[(12,29),(61,29),(70,34),(61,39),(12,39)],'Y');c.rect(12,29,8,10,'M');c.rect(20,29,4,10,'N');poly(c,[(61,29),(70,34),(61,39)],'T');poly(c,[(67,32),(70,34),(67,36)],'D');d=round(2*sin(t*2*pi));line(c,[(12,25),(12,15+d),(70,15+d),(70,25)],'O',2);poly(c,[(12,15+d),(19,11+d),(19,19+d)],'O');poly(c,[(70,15+d),(63,11+d),(63,19+d)],'O');c.outline();return c


def frame_distance(f,n):
    c=Canvas();t=f/n
    # Two distinct places are separated by a measured stretch of road.
    c.rect(5,6,70,68,'G');c.rect(5,40,70,20,'N');c.rect(10,15,19,24,'L');poly(c,[(7,15),(19,7),(32,15)],'R');c.rect(16,28,7,11,'H');c.rect(53,17,20,22,'T');poly(c,[(50,17),(63,8),(75,17)],'B');c.rect(60,28,7,11,'D');line(c,[(19,63),(63,63)],'O',3);poly(c,[(19,63),(26,58),(26,68)],'O');poly(c,[(63,63),(56,58),(56,68)],'O');x=16+round(40*t);c.rect(x,46,12,7,'R');c.rect(x+3,47,5,4,'C');c.outline();return c


def frame_size(f,n):
    c=Canvas();t=f/n
    # Three differently sized boxes are compared against the same measuring grid.
    for x,w,h,col in ((8,13,16,'G'),(25,20,26,'B'),(50,24,41,'P')):
        y=66-h;c.rect(x,y,w,h,col);c.rect(x+2,y+2,w-4,3,'L');line(c,[(x+w//2,y),(x+w//2,y+h)],'W',1)
    c.rect(5,68,70,4,'N');d=round(3*sin(t*2*pi));line(c,[(47,25+d),(47,66),(43,66)],'O',2);poly(c,[(47,25+d),(43,31+d),(51,31+d)],'O');c.outline();return c


def frame_level(f,n):
    c=Canvas();t=f/n
    # A liquid level rises inside a tank against marked horizontal thresholds.
    c.rect(12,8,48,65,'N');c.rect(16,12,40,57,'W');y=57-round(32*t);c.rect(17,y,38,69-y,'B');c.rect(17,y,38,3,'C')
    for i in range(6):c.rect(55,16+i*9,13,2,'D')
    poly(c,[(59,y),(67,y-5),(67,y+5)],'O');c.outline();return c


def frame_limit(f,n):
    c=Canvas();t=f/n
    # A load rises toward the maximum permitted mark and stops at it.
    c.rect(9,12,62,54,'N');c.rect(13,16,54,46,'W');c.rect(13,23,54,3,'R');u=min(1,t*1.4);y=60-round(34*u);c.rect(17,y,46,62-y,'B');c.rect(17,y,46,2,'C');c.rect(7,22,6,5,'R');c.rect(67,22,6,5,'R');line(c,[(17,70),(63,70)],'D',2);c.outline();return c

NUMBERS_MEASUREMENT={
 'amount':(frame_amount,'A graduated jug measures an amount of liquid.'),
 'quantity':(frame_quantity,'A discrete collection of eight cartons is counted.'),
 'unit':(frame_unit,'One standard measuring cube is selected from a row of identical units.'),
 'length':(frame_length,'A pencil is aligned with a ruler and its two endpoints are marked.'),
 'distance':(frame_distance,'Two places are separated by a marked stretch of road.'),
 'size':(frame_size,'Three boxes of different dimensions are compared on a common baseline.'),
 'level':(frame_level,'A rising liquid surface is measured against horizontal thresholds.'),
 'limit':(frame_limit,'A rising load stops at a red maximum threshold.'),
}
