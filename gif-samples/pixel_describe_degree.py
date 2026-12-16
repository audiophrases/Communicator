"""Individually authored degree, emphasis and hierarchy scenes. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_slightly(f,n):
    c=Canvas();t=f/n
    # A door opens only a very small amount, leaving a narrow sliver of light.
    c.rect(12,5,55,70,'T');c.rect(18,11,43,58,'D')
    d=round(4*min(1,t*2));poly(c,[(18,11),(57-d,13),(57-d,66),(18,69)],'B')
    poly(c,[(57-d,13),(61,11),(61,69),(57-d,66)],'Y');c.rect(48-d,39,5,5,'O')
    line(c,[(53,74),(62,74)],'O',2);c.outline();return c


def frame_fairly(f,n):
    c=Canvas();t=f/n
    # A moderate fill level sits between empty and completely full.
    poly(c,[(22,9),(58,9),(54,71),(26,71)],'C')
    poly(c,[(26,14),(54,14),(50,66),(30,66)],'W')
    d=round(2*sin(t*2*pi));poly(c,[(28,35+d),(52,35+d),(50,66),(30,66)],'B')
    line(c,[(30,38+d),(50,38+d)],'C',2)
    for y in (17,29,41,53,65):c.rect(58,y,6,2,'D')
    poly(c,[(67,34),(76,39),(67,44)],'O');c.outline();return c


def frame_highly(f,n):
    c=Canvas();t=f/n
    # An evaluation meter advances into its highest rating band.
    c.rect(7,14,66,51,'N');c.rect(11,18,58,43,'W')
    for i in range(5):
        x=15+i*11;h=7+i*7;c.rect(x,57-h,8,h,('R','O','Y','G','G')[i])
    x=19+round(44*min(1,t*2));poly(c,[(x-5,8),(x+5,8),(x,16)],'B')
    if t>.55:line(c,[(53,68),(58,73),(68,64)],'G',3)
    c.outline();return c


def frame_totally(f,n):
    c=Canvas();t=f/n
    # An entire clear container is filled to its upper boundary.
    c.rect(17,8,46,65,'N');c.rect(22,12,36,56,'W')
    h=round(56*min(1,t*1.6));c.rect(22,68-h,36,h,'B')
    if h>2:line(c,[(24,70-h),(55,70-h)],'C',2)
    for y in (17,29,41,53,65):c.rect(63,y,7,2,'D')
    if t>.65:line(c,[(3,14),(8,19),(15,7)],'G',3)
    c.outline();return c


def frame_absolutely(f,n):
    c=Canvas();t=f/n
    # An unambiguous affirmative decision fills a large confirmation panel.
    c.rect(6,7,68,66,'G');c.rect(11,12,58,56,'g')
    p=min(1,t*2.5);pts=[(20,40),(33,54),(61,23)]
    if p<.35:line(c,[(20,40),(20+round(13*p/.35),40+round(14*p/.35))],'W',7)
    else:
        line(c,pts[:2],'W',7);q=(p-.35)/.65;line(c,[(33,54),(33+round(28*q),54-round(31*q))],'W',7)
    c.outline();return c


def frame_main(f,n):
    c=Canvas();t=f/n
    # The main entrance is larger and more prominent than the side doors.
    poly(c,[(7,24),(40,7),(73,24),(73,72),(7,72)],'T')
    c.rect(12,43,12,29,'D');c.rect(56,43,12,29,'D')
    c.rect(28,30,24,42,'B');c.rect(31,34,18,34,'C');c.rect(39,34,3,34,'B')
    d=round(2*sin(t*2*pi));poly(c,[(34,16+d),(46,16+d),(46,21+d),(52,21+d),(40,30+d),(28,21+d),(34,21+d)],'Y')
    c.outline();return c


def frame_major(f,n):
    c=Canvas();t=f/n
    # A large major road carries most traffic while minor roads branch off it.
    c.rect(4,4,72,72,'G');c.rect(26,4,28,72,'D');c.rect(4,20,22,10,'n');c.rect(54,48,22,10,'n')
    for y in range(8,74,14):c.rect(39,y,2,7,'W')
    for x,y,col in ((29,9,'R'),(43,37,'B'),(29,60,'Y')):
        yy=7+int((y+t*24)%51);c.rect(x,yy,8,15,col);c.rect(x+1,yy+3,6,4,'C')
    c.outline();return c


def frame_leading(f,n):
    c=Canvas();t=f/n
    # A lead cyclist stays ahead of two following riders.
    c.rect(4,63,72,9,'N')
    for x,y,col in ((14,53,'B'),(35,46,'P'),(59,34,'Y')):
        for dx in (-8,8):
            line(c,[(x+dx+round(7*cos(i*pi/8)),y+round(7*sin(i*pi/8))) for i in range(17)],'D',2)
        line(c,[(x-8,y),(x,y-8),(x+8,y),(x-8,y)],col,2)
        c.rect(x-4,y-22,8,8,'S');c.rect(x-5,y-23,10,3,col);line(c,[(x,y-14),(x+3,y-7)],col,5)
        d=round(3*sin(t*4*pi));line(c,[(x+2,y-8),(x-2+d,y-2)],'D',2)
    c.outline();return c

DEGREE={
 'slightly':(frame_slightly,'A door opens just a little, leaving a narrow sliver of light.'),
 'fairly':(frame_fairly,'A glass is moderately filled, between empty and completely full.'),
 'highly':(frame_highly,'An evaluation indicator advances toward the highest rating band.'),
 'totally':(frame_totally,'An entire container fills to its upper boundary.'),
 'absolutely':(frame_absolutely,'A large confirmation mark appears in full, expressing emphatic agreement.'),
 'main':(frame_main,'A prominent central entrance contrasts with smaller side entrances.'),
 'major':(frame_major,'A broad major road carries traffic past smaller side roads.'),
 'leading':(frame_leading,'A lead cyclist stays ahead of the following riders.'),
}
