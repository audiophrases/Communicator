"""Individually authored multiples of ten. Numerals and countable groups establish exact quantities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_numbers_single_digits import numeral
from math import sin,pi,cos


def frame_thirty(f,n):
    c=Canvas();t=f/n;numeral(c,30)
    # Thirty buttons are arranged in three separate rows of ten.
    c.rect(5,38,70,36,'L');k=min(29,int(t*30))
    for i in range(30):
        x=9+i%10*7;y=44+i//10*11;col=('R','B','G')[i//10];poly(c,[(x+round(3*cos(a*pi/8)),y+round(4*sin(a*pi/8))) for a in range(16)],col);c.rect(x-1,y-1,1,1,'W');c.rect(x+1,y+1,1,1,'W')
        if i==k:c.rect(x-2,y+5,5,2,'O')
    c.outline();return c


def frame_forty(f,n):
    c=Canvas();t=f/n;numeral(c,40)
    # Four ten-hole trays each contain exactly ten glass marbles.
    k=min(3,int(t*4))
    for j in range(4):
        x0=6+(j%2)*35;y0=38+(j//2)*18;c.rect(x0,y0,33,16,'H');c.rect(x0+1,y0+1,31,14,'T')
        for i in range(10):
            x=x0+4+i%5*6;y=y0+4+i//5*7;c.rect(x-2,y-2,5,5,'C');c.rect(x-1,y-1,2,2,'W')
        if j==k:c.rect(x0,y0,33,1,'Y')
    c.outline();return c


def frame_fifty(f,n):
    c=Canvas();t=f/n;numeral(c,50)
    # Five strips of ten postage stamps make a sheet of fifty.
    c.rect(5,37,70,37,'W');k=min(4,int(t*5))
    for j in range(5):
        for i in range(10):
            x=7+i*7;y=39+j*7;c.rect(x,y,6,6,'N');c.rect(x+1,y+1,4,4,'P' if j==k else 'B');c.rect(x+2,y+2,2,2,'Y')
    c.outline();return c


def frame_sixty(f,n):
    c=Canvas();t=f/n;numeral(c,60)
    # Sixty tick marks around a clock represent sixty seconds in a minute.
    x=40;y=56;r=18;poly(c,[(x+round(r*cos(a*pi/40)),y+round(r*sin(a*pi/40))) for a in range(80)],'W')
    for i in range(60):
        a=i*pi/30;xx=x+round(16*sin(a));yy=y-round(16*cos(a));c.rect(xx,yy,1,1,'R' if i<=int(t*60) else 'D')
    a=t*2*pi;line(c,[(x,y),(x+round(13*sin(a)),y-round(13*cos(a)))],'B',2);c.rect(38,54,5,5,'R');c.outline();return c


def frame_seventy(f,n):
    c=Canvas();t=f/n;numeral(c,70)
    # Seven strings of ten beads form a seventy-bead counting frame.
    c.rect(5,37,70,37,'H');c.rect(8,40,64,31,'W');k=min(6,int(t*7))
    for j in range(7):
        y=41+j*4;c.rect(8,y+1,64,1,'N')
        for i in range(10):
            x=11+i*6;c.rect(x,y,4,3,'Y' if j==k else ('G' if j%2 else 'B'))
    c.outline();return c


def frame_eighty(f,n):
    c=Canvas();t=f/n;numeral(c,80)
    # Eight small packets each show a two-by-five arrangement of ten tablets.
    k=min(7,int(t*8))
    for j in range(8):
        x0=5+j%4*18;y0=37+j//4*19;c.rect(x0,y0,16,17,'N');c.rect(x0+1,y0+1,14,15,'W')
        for i in range(10):
            x=x0+3+i%2*7;y=y0+2+i//2*3;c.rect(x,y,4,2,'P')
        if j==k:c.rect(x0,y0,16,1,'O')
    c.outline();return c


def frame_ninety(f,n):
    c=Canvas();t=f/n;numeral(c,90)
    # Nine full ten-unit blocks form a base-ten counting display.
    k=min(8,int(t*9))
    for j in range(9):
        x0=7+j%3*23;y0=38+j//3*12;c.rect(x0,y0,20,10,'D')
        for i in range(10):
            x=x0+1+i%5*4;y=y0+1+i//5*4;c.rect(x,y,3,3,'Y' if j==k else 'C')
    c.outline();return c

NUMBERS_TENS={
 'thirty':(frame_thirty,'The numeral 30 accompanies three rows of ten buttons.'),
 'forty':(frame_forty,'The numeral 40 accompanies four trays of ten glass marbles.'),
 'fifty':(frame_fifty,'The numeral 50 accompanies five strips of ten postage stamps.'),
 'sixty':(frame_sixty,'The numeral 60 accompanies sixty second marks around a moving clock hand.'),
 'seventy':(frame_seventy,'The numeral 70 accompanies seven strings of ten counting beads.'),
 'eighty':(frame_eighty,'The numeral 80 accompanies eight packets each containing ten tablets.'),
 'ninety':(frame_ninety,'The numeral 90 accompanies nine full blocks of ten units.'),
}
