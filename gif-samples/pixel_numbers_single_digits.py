"""Hand-designed numerical scenes. Each numeral is paired with an exact, independently illustrated quantity. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def numeral(c,v):
    # Shared numeral typography is intentional: it supplies exact numerical identity.
    if v<10:digit(c,31,5,v,'D',6)
    else:
        digit(c,19,5,v//10,'D',6);digit(c,43,5,v%10,'D',6)


def frame_zero(f,n):
    c=Canvas();t=f/n;numeral(c,0)
    # An empty transparent jar contains no objects.
    c.rect(23,39,34,6,'N');c.rect(25,45,30,27,'C');c.rect(28,48,24,21,'W');c.rect(28,49,3,18,'C');c.rect(24,70,32,4,'N');d=round(2*sin(t*2*pi));line(c,[(34,50+d),(34,58+d)],'C',2);c.outline();return c


def frame_one(f,n):
    c=Canvas();t=f/n;numeral(c,1)
    # Exactly one candle stands on a holder.
    c.rect(34,49,12,20,'W');c.rect(34,65,12,4,'L');c.rect(39,44,2,6,'D');d=round(2*sin(t*4*pi));poly(c,[(40,43),(35,40),(40,34+d),(45,40)],'O');c.rect(38,39,4,4,'Y');c.rect(26,69,28,5,'T');c.outline();return c


def frame_two(f,n):
    c=Canvas();t=f/n;numeral(c,2)
    # Exactly two cherries hang from separate stems.
    d=round(2*sin(t*2*pi));line(c,[(40,40),(28+d,56)],'g',3);line(c,[(40,40),(52-d,56)],'g',3);poly(c,[(40,40),(48,35),(57,38),(49,43)],'G')
    for x,y in ((28+d,61),(52-d,61)):
        poly(c,[(x+round(10*cos(a*pi/12)),y+round(10*sin(a*pi/12))) for a in range(24)],'R');c.rect(x-5,y-5,4,4,'L')
    c.outline();return c


def frame_three(f,n):
    c=Canvas();t=f/n;numeral(c,3)
    # Exactly three fish swim in a small aquarium.
    c.rect(6,39,68,34,'C');c.rect(6,69,68,4,'B');d=round(3*sin(t*2*pi))
    for x,y,col in ((19,49,'O'),(41,61,'P'),(62,48,'Y')):
        x+=d;poly(c,[(x-7,y),(x-2,y-5),(x+6,y-4),(x+9,y),(x+6,y+4),(x-2,y+5)],col);poly(c,[(x-7,y),(x-13,y-5),(x-13,y+5)],col);c.rect(x+4,y-2,2,2,'D')
    c.outline();return c


def frame_four(f,n):
    c=Canvas();t=f/n;numeral(c,4)
    # Exactly four windmill sails turn around a central hub.
    c.rect(37,56,6,17,'H');a=t*pi/2
    for i in range(4):
        q=a+i*pi/2;dx=cos(q);dy=sin(q);px=-dy;py=dx;poly(c,[(40+round(dx*3),55+round(dy*3)),(40+round(dx*17),55+round(dy*17)),(40+round(dx*17+px*7),55+round(dy*17+py*7)),(40+round(dx*4+px*5),55+round(dy*4+py*5))],'R' if i%2==0 else 'B')
    c.rect(37,52,7,7,'Y');c.outline();return c


def frame_five(f,n):
    c=Canvas();t=f/n;numeral(c,5)
    # Five fingers of an open hand make the quantity immediately countable.
    c.rect(28,54,30,18,'S');c.rect(36,69,16,6,'s');d=round(2*sin(t*2*pi))
    for x,y,h in ((28,43,15),(36,37,21),(44,40,18),(52,46,12)):c.rect(x,y,7,h,'S');c.rect(x+1,y+1,5,4,'L')
    poly(c,[(29,58),(19,50+d),(15,53+d),(19,61+d),(29,67)],'S');line(c,[(35,60),(43,57),(51,61)],'s',2);c.outline();return c


def frame_six(f,n):
    c=Canvas();t=f/n;numeral(c,6)
    # Six eggs sit in two rows of three in an open carton.
    poly(c,[(8,45),(72,45),(67,73),(13,73)],'T');c.rect(11,43,58,8,'H');k=min(5,int(t*6))
    for i in range(6):
        x=19+i%3*21;y=48+i//3*15;poly(c,[(x-7,y+6),(x-7,y),(x-3,y-7),(x+3,y-7),(x+7,y),(x+7,y+6),(x,y+9)],'W');c.rect(x-3,y-2,3,4,'L')
        if i==k:c.rect(x-3,y+10,7,2,'Y')
    c.outline();return c


def frame_seven(f,n):
    c=Canvas();t=f/n;numeral(c,7)
    # Seven distinct rainbow bands remain countable while a highlight travels across them.
    for i,col in enumerate(('R','O','Y','G','C','B','P')):
        r=32-i*4;pts=[(40+round(r*cos(a*pi/24)),72-round(r*sin(a*pi/24))) for a in range(25)];line(c,pts,col,3)
    a=t*pi;x=40+round(32*cos(a));y=72-round(32*sin(a));c.rect(x-1,y-1,3,3,'W');c.outline();return c


def frame_eight(f,n):
    c=Canvas();t=f/n;numeral(c,8)
    # An octopus has exactly eight individually visible arms.
    d=round(2*sin(t*2*pi));poly(c,[(27,49),(30,40),(40,37),(50,40),(53,49),(51,57),(29,57)],'P');c.rect(34,46,4,4,'W');c.rect(43,46,4,4,'W');c.rect(35,47,2,2,'D');c.rect(44,47,2,2,'D')
    for i in range(8):
        x=11+i*8;y=68+(d if i%2 else -d);line(c,[(30+i*3,55),(x,61),(x,y),(x+3,y+2)],'P',4);c.rect(x,y-2,2,2,'M')
    c.outline();return c


def frame_nine(f,n):
    c=Canvas();t=f/n;numeral(c,9)
    # Exactly nine tiles form a three-by-three mosaic.
    cols=('R','B','Y','G','P','O','C','M','T');k=min(8,int(t*9))
    for i,col in enumerate(cols):
        x=17+i%3*16;y=38+i//3*12;c.rect(x,y,13,10,col);c.rect(x+2,y+2,9,2,'L' if i==k else 'W')
    c.outline();return c

NUMBERS_SINGLE_DIGITS={
 'zero':(frame_zero,'The numeral 0 appears above an empty jar containing no objects.'),
 'one':(frame_one,'The numeral 1 appears above exactly one lit candle.'),
 'two':(frame_two,'The numeral 2 appears above exactly two cherries.'),
 'three':(frame_three,'The numeral 3 appears above exactly three swimming fish.'),
 'four':(frame_four,'The numeral 4 appears above four rotating windmill sails.'),
 'five':(frame_five,'The numeral 5 appears above an open hand displaying five fingers.'),
 'six':(frame_six,'The numeral 6 appears above six eggs arranged in two rows of three.'),
 'seven':(frame_seven,'The numeral 7 appears above seven distinct rainbow bands.'),
 'eight':(frame_eight,'The numeral 8 appears above an octopus with eight individually drawn arms.'),
 'nine':(frame_nine,'The numeral 9 appears above a mosaic of exactly nine tiles.'),
}
