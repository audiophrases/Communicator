"""Individually authored large-number illustrations. Exact numeral notation is necessary for quantities that cannot be counted at button scale. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_hundred(f,n):
    c=Canvas();t=f/n
    for i,v in enumerate((1,0,0)):digit(c,17+i*17,5,v,'D',4)
    # One hundred discrete units form a square ten-by-ten counting array.
    c.rect(16,28,48,47,'D');k=min(99,int(t*100))
    for i in range(100):
        x=18+i%10*4;y=30+i//10*4;c.rect(x,y,3,3,'Y' if i<=k else 'C')
    c.outline();return c


def frame_thousand(f,n):
    c=Canvas();t=f/n
    # Ten layers of a hundred units form a base-ten thousand cube.
    for i,v in enumerate((1,0,0,0)):digit(c,11+i*16,5,v,'D',4)
    poly(c,[(13,37),(34,25),(67,38),(46,50)],'C');poly(c,[(13,37),(46,50),(46,74),(13,61)],'B');poly(c,[(46,50),(67,38),(67,62),(46,74)],'b')
    for i in range(1,10):
        a=i/10;line(c,[(13+round(21*a),37-round(12*a)),(46+round(21*a),50-round(12*a))],'W',1);line(c,[(13+round(33*a),37+round(13*a)),(34+round(33*a),25+round(13*a))],'N',1)
    for i in range(1,10):
        a=i/10;line(c,[(13,37+round(24*a)),(46,50+round(24*a)),(67,38+round(24*a))],'D',1)
    d=round(4*sin(t*2*pi));line(c,[(13,37+d),(46,50+d),(67,38+d)],'Y',2);c.outline();return c


def frame_million(f,n):
    c=Canvas();t=f/n
    # Exact notation is shown above a dense crowd, conveying the much larger scale.
    for i,v in enumerate((1,0,0,0,0,0,0)):
        x=5+i*10+(2 if i>=1 else 0)+(2 if i>=4 else 0);digit(c,x,6,v,'D',2)
    c.rect(13,16,2,2,'D');c.rect(45,16,2,2,'D');c.rect(5,25,70,49,'L');c.rect(5,67,70,7,'N')
    for row in range(6):
        for col in range(10):
            x=9+col*6+(row%2)*2;y=29+row*7;skin=('S','E','T')[((row*7)+col)%3];shirt=('B','G','P','R','O')[(row+col)%5];c.rect(x,y,3,3,skin);c.rect(x-1,y+3,5,4,shirt)
    y=28+round(35*t);c.rect(6,y,68,1,'Y');c.outline();return c


def frame_billion(f,n):
    c=Canvas();t=f/n
    # Exact notation is divided into two rows; a city-scale view communicates an immense quantity.
    for i,v in enumerate((1,0,0,0)):digit(c,14+i*14,5,v,'D',3)
    c.rect(25,20,2,2,'D');c.rect(26,21,2,2,'D')
    for i in range(6):digit(c,12+i*10,26,0,'D',2)
    c.rect(40,36,2,2,'D');c.rect(5,41,70,33,'D');c.rect(5,70,70,4,'N')
    for i,(x,h,w,col) in enumerate(((7,18,8,'N'),(17,26,10,'B'),(29,20,8,'P'),(39,29,12,'n'),(53,21,9,'B'),(64,15,8,'N'))):
        y=70-h;c.rect(x,y,w,h,col)
        for yy in range(y+3,67,5):
            for xx in range(x+2,x+w-1,4):c.rect(xx,yy,2,2,'Y' if (xx+yy+int(t*4))%4 else 'C')
    c.outline();return c

NUMBERS_LARGE={
 'hundred':(frame_hundred,'The numeral 100 accompanies a ten-by-ten array of one hundred countable units.'),
 'thousand':(frame_thousand,'The numeral 1000 accompanies a conceptual base-ten cube of ten layers of one hundred units.'),
 'million':(frame_million,'The exact numeral 1,000,000 accompanies an illustrative dense crowd, not a literal count of one million people.'),
 'billion':(frame_billion,'The exact numeral 1,000,000,000 is arranged in grouped rows above an illustrative city skyline, not a literal count.'),
}
