"""Individually authored numerical scenes from sixteen to twenty. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_numbers_single_digits import numeral
from math import sin,pi,cos


def frame_sixteen(f,n):
    c=Canvas();t=f/n;numeral(c,16)
    # Sixteen squares form a four-by-four chocolate bar.
    c.rect(12,37,56,37,'H');k=min(15,int(t*16))
    for i in range(16):
        x=15+i%4*13;y=39+i//4*8;c.rect(x,y,11,7,'T');c.rect(x+1,y+1,9,2,'Y' if i==k else 'L');c.rect(x+9,y+3,1,3,'H')
    c.outline();return c


def frame_seventeen(f,n):
    c=Canvas();t=f/n;numeral(c,17)
    # Seventeen coins are arranged in two full rows of eight plus one separate coin.
    c.rect(5,38,70,36,'L');k=min(16,int(t*17))
    for i in range(17):
        x=9+i%8*8 if i<16 else 40;y=46+i//8*11 if i<16 else 68
        poly(c,[(x+round(3*cos(a*pi/8)),y+round(4*sin(a*pi/8))) for a in range(16)],'Y');c.rect(x-1,y-2,2,4,'W' if i==k else 'O')
    c.outline();return c


def frame_eighteen(f,n):
    c=Canvas();t=f/n;numeral(c,18)
    # Eighteen candles are arranged in three clearly separated rows of six.
    c.rect(5,38,70,36,'T');k=min(17,int(t*18))
    for i in range(18):
        x=10+i%6*11;y=43+i//6*11;c.rect(x,y,4,7,'W');c.rect(x+1,y-2,2,3,'D');c.rect(x,y-4,4,3,'Y' if i<=k else 'N');c.rect(x+3,y+1,1,5,'L')
    c.outline();return c


def frame_nineteen(f,n):
    c=Canvas();t=f/n;numeral(c,19)
    # Nineteen domino tiles fill a twenty-slot display with one empty slot.
    c.rect(6,38,68,36,'N');k=min(18,int(t*19))
    for i in range(20):
        x=9+i%10*6;y=41+i//10*16
        if i==19:c.rect(x,y,5,13,'D');continue
        c.rect(x,y,5,13,'W');c.rect(x,y+6,5,1,'N');c.rect(x+2,y+2,1,2,'K');c.rect(x+1,y+9,1,1,'K');c.rect(x+3,y+11,1,1,'K')
        if i==k:c.rect(x,y+13,5,2,'Y')
    c.outline();return c


def frame_twenty(f,n):
    c=Canvas();t=f/n;numeral(c,20)
    # Two distinct bundles of ten pencils are counted in sequence.
    k=min(19,int(t*20))
    for j in range(2):
        x0=7+j*35
        for i in range(10):
            x=x0+i*3;y=43;c.rect(x,y,2,24,'Y' if j==0 else 'B');poly(c,[(x,y),(x+1,y-5),(x+2,y)],'T');c.rect(x+1,y-5,1,2,'D');c.rect(x,y+23,2,4,'M')
            if j*10+i==k:c.rect(x,72,2,3,'O')
        c.rect(x0-1,54,31,5,'R')
    c.outline();return c

NUMBERS_TEENS_SECOND={
 'sixteen':(frame_sixteen,'The numeral 16 accompanies a four-by-four chocolate bar.'),
 'seventeen':(frame_seventeen,'The numeral 17 accompanies two rows of eight coins and one separate coin.'),
 'eighteen':(frame_eighteen,'The numeral 18 accompanies three rows of six candles.'),
 'nineteen':(frame_nineteen,'The numeral 19 accompanies nineteen domino tiles in a twenty-slot display.'),
 'twenty':(frame_twenty,'The numeral 20 accompanies two bundles of ten pencils.'),
}
