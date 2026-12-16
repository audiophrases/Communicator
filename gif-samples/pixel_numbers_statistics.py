"""Individually authored statistics, proportions and numerical precision. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_exactly(f,n):
    c=Canvas();t=f/n
    # Exactly five counters fill five available spaces without any surplus.
    c.rect(6,43,68,29,'T');u=min(1,t*1.35)
    for i in range(5):
        x=13+i*13;c.rect(x-5,49,11,15,'H');y=15+round(38*u);c.rect(x-4,y,9,10,'B');c.rect(x-2,y+2,5,3,'C')
    digit(c,34,5,5,'D',2)
    if u>.95:line(c,[(31,66),(37,71),(49,63)],'G',3)
    c.outline();return c


def frame_average(f,n):
    c=Canvas();t=f/n
    # Three bars of heights two, four and six are redistributed into equal heights of four.
    c.rect(7,7,66,66,'L');c.rect(11,63,58,3,'D');u=min(1,t*1.35);heights=(round(2+2*u),4,round(6-2*u))
    for i,h in enumerate(heights):
        x=16+i*19
        for j in range(h):c.rect(x,54-j*8,13,7,('B','G','P')[i])
    line(c,[(11,32),(69,32)],'O',2);digit(c,35,12,4,'D',2);c.outline();return c


def frame_figure(f,n):
    c=Canvas();t=f/n
    # A numerical figure is selected on a printed ledger.
    c.rect(8,6,64,68,'W');c.rect(8,6,64,10,'B');c.rect(38,20,2,48,'N')
    for j,vals in enumerate(((1,2),(4,7),(8,5))):
        y=23+j*16;c.rect(13,y+2,20,3,'N');c.rect(13,y+7,15,2,'N')
        for i,v in enumerate(vals):digit(c,44+i*10,y,v,'D',2)
    d=round(2*sin(t*2*pi));line(c,[(42,37+d),(65,37+d),(65,51+d),(42,51+d),(42,37+d)],'O',2);c.outline();return c


def frame_percentage(f,n):
    c=Canvas();t=f/n
    # Twenty-five cells of a hundred-cell grid display a quarter as a percentage.
    c.rect(5,15,48,48,'N');k=min(25,round(t*34))
    for i in range(100):
        x=7+i%10*4;y=17+i//10*4;c.rect(x,y,3,3,'G' if i<k else 'W')
    digit(c,56,22,2,'D',2);digit(c,65,22,5,'D',2);c.rect(56,42,5,5,'B');c.rect(66,52,5,5,'B');line(c,[(56,57),(71,41)],'B',2);c.outline();return c


def frame_per_cent(f,n):
    c=Canvas();t=f/n
    # The percent sign accompanies a rotating highlight around a half-filled proportion chart.
    cx=25;cy=40;r=20;poly(c,[(cx+round(r*cos(a*pi/32)),cy+round(r*sin(a*pi/32))) for a in range(64)],'N');pts=[(cx,cy)]+[(cx+round(r*cos(-pi/2+a*pi/32)),cy+round(r*sin(-pi/2+a*pi/32))) for a in range(33)];poly(c,pts,'B');digit(c,49,10,5,'D',2);digit(c,59,10,0,'D',2);c.rect(50,34,9,9,'G');c.rect(52,36,5,5,'W');c.rect(64,55,9,9,'G');c.rect(66,57,5,5,'W');line(c,[(49,65),(73,33)],'G',4);a=t*2*pi;x=cx+round(22*cos(a));y=cy+round(22*sin(a));c.rect(x-1,y-1,3,3,'Y');c.outline();return c


def frame_range(f,n):
    c=Canvas();t=f/n
    # A span of allowable numerical values is marked between two endpoints.
    c.rect(6,37,68,5,'N');c.rect(23,37,35,5,'B')
    for i in range(9):x=8+i*8;c.rect(x,34,2,12,'D');digit(c,x-1,48,i,'D',1)
    for x in (23,58):c.rect(x,26,3,23,'R')
    x=26+round(28*(.5+.5*sin(t*2*pi)));poly(c,[(x-5,12),(x+5,12),(x+5,21),(x,29),(x-5,21)],'Y');line(c,[(23,60),(23,67),(58,67),(58,60)],'O',2);c.outline();return c


def frame_rate(f,n):
    c=Canvas();t=f/n
    # Identical production intervals each yield three units, illustrating output per unit of time.
    from pixel_time_dayparts import clock
    clock(c,20,24,12,0,14);clock(c,60,24,12,1,14);c.rect(8,44,64,5,'N');c.rect(9,66,62,4,'D');k=min(5,int(t*6))
    for i in range(6):
        x=10+i*10;c.rect(x,53,8,11,'B' if i<=k else 'N');c.rect(x+2,55,4,3,'C')
    c.rect(39,44,2,26,'O');c.outline();return c


def frame_statistic(f,n):
    c=Canvas();t=f/n
    # Recorded observations are summarized into a simple three-category bar chart.
    c.rect(6,6,68,68,'W');c.rect(6,6,68,8,'P');line(c,[(13,21),(13,65),(69,65)],'D',2);u=min(1,t*1.4)
    for i,h in enumerate((16,33,24)):
        x=20+i*17;v=max(1,round(h*u));c.rect(x,64-v,12,v,('B','G','O')[i]);c.rect(x,69,12,3,('B','G','O')[i])
    for y in (28,40,52):c.rect(9,y,4,1,'N')
    c.outline();return c

NUMBERS_STATISTICS={
 'exactly':(frame_exactly,'Exactly five counters fill five available spaces with none left over.'),
 'average':(frame_average,'Quantities of two, four and six are redistributed into three equal quantities of four.'),
 'figure':(frame_figure,'A numerical figure is highlighted in a ledger.'),
 'percentage':(frame_percentage,'A hundred-cell grid fills to twenty-five percent.'),
 'per cent':(frame_per_cent,'A half-filled proportion chart accompanies the notation 50 and a percent sign.'),
 'range':(frame_range,'A span of numerical values is marked between two fixed endpoints.'),
 'rate':(frame_rate,'Equal time intervals are associated with equal production quantities.'),
 'statistic':(frame_statistic,'Recorded numerical observations are summarized in a three-category bar chart.'),
}
