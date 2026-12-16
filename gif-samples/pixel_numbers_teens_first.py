"""Individual numerical illustrations from ten to fifteen. Exact numeral and object counts are intentional. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_numbers_single_digits import numeral
from math import sin,pi,cos


def frame_ten(f,n):
    c=Canvas();t=f/n;numeral(c,10)
    # Two open hands each display five fingers.
    d=round(2*sin(t*2*pi))
    for x,sgn in ((10,1),(70,-1)):
        def xx(a):return x+sgn*a
        poly(c,[(xx(0),54),(xx(23),54),(xx(23),69),(xx(7),69),(xx(0),63)],'S')
        for a,y,h in ((0,44,14),(6,37,21),(12,39,19),(18,45,13)):
            l=min(xx(a),xx(a+5));c.rect(l,y,5,h,'S');c.rect(l+1,y+1,3,3,'L')
        poly(c,[(xx(22),55),(xx(29),48+d),(xx(33),51+d),(xx(28),61+d),(xx(22),65)],'S');c.rect(min(xx(7),xx(19)),69,12,5,'B')
    c.outline();return c


def frame_eleven(f,n):
    c=Canvas();t=f/n;numeral(c,11)
    # Eleven football players occupy a goalkeeper and a 4-4-2 formation.
    c.rect(6,38,68,36,'G');line(c,[(8,40),(72,40),(72,72),(8,72),(8,40)],'W',1);c.rect(8,51,5,12,'W');line(c,[(40,40),(40,72)],'W',1)
    pts=[(16,56),(27,44),(27,52),(27,60),(27,68),(44,44),(44,52),(44,60),(44,68),(62,49),(62,63)]
    k=min(10,int(t*11))
    for i,(x,y) in enumerate(pts):
        c.rect(x-2,y-3,5,4,'E');c.rect(x-3,y+1,7,5,'Y' if i==0 else 'B');
        if i==k:c.rect(x-3,y+6,7,2,'O')
    c.outline();return c


def frame_twelve(f,n):
    c=Canvas();t=f/n;numeral(c,12)
    # Twelve hour markers surround a rotating clock hand.
    cx=40;cy=55;r=18;poly(c,[(cx+round(r*cos(a*pi/24)),cy+round(r*sin(a*pi/24))) for a in range(48)],'W')
    k=int(t*12)
    for i in range(12):
        a=i*pi/6-pi/2;x=cx+round(14*cos(a));y=cy+round(14*sin(a));c.rect(x-1,y-1,3,3,'O' if i==k else 'D')
    a=t*2*pi;line(c,[(cx,cy),(cx+round(11*sin(a)),cy-round(11*cos(a)))],'B',2);c.rect(38,53,5,5,'R');c.outline();return c


def frame_thirteen(f,n):
    c=Canvas();t=f/n;numeral(c,13)
    # A baker's dozen: twelve bread rolls in a tray and one extra roll.
    c.rect(6,38,53,35,'T');c.rect(9,41,47,29,'L');k=min(12,int(t*13))
    for i in range(12):
        x=14+i%4*12;y=45+i//4*9;poly(c,[(x-4,y),(x-2,y-3),(x+3,y-3),(x+5,y),(x+4,y+3),(x-4,y+3)],'O');c.rect(x-2,y-2,4,1,'W' if i==k else 'Y')
    d=round(2*sin(t*2*pi));poly(c,[(62,54+d),(65,50+d),(71,50+d),(75,54+d),(74,59+d),(63,59+d)],'O');c.rect(66,52+d,5,2,'Y');c.outline();return c


def frame_fourteen(f,n):
    c=Canvas();t=f/n;numeral(c,14)
    # Exactly fourteen beads are arranged on a pair of counting rods.
    c.rect(6,40,68,34,'H');c.rect(10,44,60,26,'W');k=min(13,int(t*14))
    for row in range(2):
        y=49+row*13;c.rect(10,y,60,2,'N')
        for i in range(7):
            x=14+i*8;c.rect(x-3,y-4,7,10,'P' if row else 'G');c.rect(x-2,y-3,2,7,'Y' if row*7+i==k else 'L')
    c.outline();return c


def frame_fifteen(f,n):
    c=Canvas();t=f/n;numeral(c,15)
    # Fifteen seedlings stand in three countable rows of five pots.
    c.rect(6,38,68,36,'L');k=min(14,int(t*15))
    for i in range(15):
        x=13+i%5*13;y=42+i//5*11;poly(c,[(x-4,y+3),(x+5,y+3),(x+3,y+9),(x-2,y+9)],'T');c.rect(x,y-2,2,6,'g');c.rect(x-3,y-3,4,3,'G');c.rect(x+1,y-4,4,3,'G');
        if i==k:c.rect(x-3,y+9,7,2,'Y')
    c.outline();return c

NUMBERS_TEENS_FIRST={
 'ten':(frame_ten,'The numeral 10 accompanies two open hands with five fingers each.'),
 'eleven':(frame_eleven,'The numeral 11 accompanies eleven football players in a goalkeeper and 4-4-2 formation.'),
 'twelve':(frame_twelve,'The numeral 12 accompanies twelve hour markers around a clock.'),
 'thirteen':(frame_thirteen,'The numeral 13 accompanies twelve rolls in a baking tray plus one additional roll.'),
 'fourteen':(frame_fourteen,'The numeral 14 accompanies two counting rods holding seven beads each.'),
 'fifteen':(frame_fifteen,'The numeral 15 accompanies three rows of five potted seedlings.'),
}
