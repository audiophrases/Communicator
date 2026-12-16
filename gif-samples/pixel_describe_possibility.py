"""Individually designed concepts of possibility, independence and involvement."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_impossible(f,n):
    c=Canvas();t=f/n
    # A large rigid square cannot pass through a much smaller opening.
    c.rect(5,9,70,14,'N');c.rect(5,51,70,14,'N')
    c.rect(52,23,23,10,'N');c.rect(52,41,23,10,'N')
    x=8+round(12*abs(sin(t*pi)));c.rect(x,26,29,29,'B');c.rect(x+3,29,23,4,'C')
    if t>.35:
        line(c,[(58,28),(73,45)],'R',4);line(c,[(73,28),(58,45)],'R',4)
    c.outline();return c


def frame_likely(f,n):
    c=Canvas();t=f/n
    # Most balls in a transparent container are green, making green the likely draw.
    c.rect(10,9,60,56,'C');c.rect(14,13,52,48,'W')
    for i in range(12):
        x=22+(i%4)*12;y=22+(i//4)*14
        col='G' if i<10 else 'R'
        poly(c,[(x-5,y-3),(x-3,y-5),(x+3,y-5),(x+5,y-3),(x+5,y+3),(x+3,y+5),(x-3,y+5),(x-5,y+3)],col)
        c.rect(x-3,y-3,3,2,'L')
    d=round(2*sin(t*2*pi));poly(c,[(35,67),(45,67),(45,71),(50,71),(40,77-d),(30,71),(35,71)],'G')
    c.outline();return c


def frame_independent(f,n):
    c=Canvas();t=f/n
    # A person ties their own shoe without assistance.
    poly(c,[(5,7),(28,7),(32,34),(24,49),(9,45)],'B')
    poly(c,[(9,44),(25,44),(34,53),(51,56),(59,64),(55,72),(8,72),(5,63)],'R');c.rect(8,67,48,5,'W')
    d=round(5*sin(t*2*pi))
    poly(c,[(75,10),(75,25),(48,41),(40,47),(34,43),(37,35),(53,24)],'S')
    poly(c,[(40,11),(49,11),(52,25),(43,38),(35,42),(29,37),(34,26)],'S')
    line(c,[(26,51),(35,43),(43+d,48),(36,54),(26,51)],'W',2)
    line(c,[(35,51),(45,43),(51-d,47),(47,53),(35,51)],'W',2)
    c.outline();return c


def frame_indirect(f,n):
    c=Canvas();t=f/n
    # A route reaches its destination only after passing through an intermediate stop.
    for x,y,col in ((8,12,'B'),(53,12,'P'),(53,53,'G')):
        c.rect(x,y+9,20,16,'T');poly(c,[(x-2,y+9),(x+10,y),(x+22,y+9)],col);c.rect(x+7,y+16,6,9,'D')
    line(c,[(28,31),(47,31),(47,50),(62,50),(62,53)],'O',4)
    p=t*3
    if p<1:x,y=29+round(17*p),31
    elif p<2:x,y=47,31+round(19*(p-1))
    else:x,y=47+round(15*(p-2)),50
    c.rect(x-3,y-3,7,7,'Y')
    c.outline();return c


def frame_involved(f,n):
    c=Canvas();t=f/n
    # Three participants assemble one shared project, each contributing a piece.
    for x,y,col in ((17,9,'B'),(63,9,'P'),(40,56,'G')):
        c.rect(x-6,y,13,13,'E');c.rect(x-6,y,13,4,'H');c.rect(x-9,y+13,19,10,col)
        c.rect(x-3,y+6,2,2,'K');c.rect(x+3,y+6,2,2,'K')
    c.rect(29,31,22,22,'T');c.rect(33,35,14,14,'Y')
    d=round(5*sin(t*2*pi));line(c,[(20,28),(24,36),(29,37+d)],'S',4);line(c,[(60,28),(56,36),(51,37-d)],'E',4);line(c,[(40,67),(40,54)],'S',4)
    c.outline();return c


def frame_included(f,n):
    c=Canvas();t=f/n
    # All three objects, including the final one, are inside the same package.
    poly(c,[(9,37),(71,37),(66,73),(14,73)],'T');c.rect(14,65,52,8,'t')
    poly(c,[(9,37),(3,24),(22,18),(30,37)],'Y');poly(c,[(71,37),(77,24),(58,18),(50,37)],'Y')
    c.rect(20,41,15,20,'B');c.rect(43,41,15,20,'G')
    y=4+round(37*min(1,t*1.8));c.rect(33,y,14,17,'R');c.rect(36,y+3,8,4,'M')
    if t>.65:line(c,[(29,65),(36,72),(50,59)],'W',3)
    c.outline();return c


def frame_ideal(f,n):
    c=Canvas();t=f/n
    # A key precisely matches its lock, conveying the ideal fit.
    c.rect(48,31,25,38,'Y');c.rect(52,35,17,30,'y')
    poly(c,[(52,31),(52,17),(57,10),(66,10),(70,17),(70,31),(65,31),(65,20),(62,16),(59,20),(59,31)],'N')
    c.rect(58,43,5,12,'K');c.rect(56,43,9,5,'K')
    x=7+round(15*min(1,t*2));poly(c,[(x,40),(x+5,35),(x+14,35),(x+19,40),(x+19,50),(x+14,55),(x+5,55),(x,50)],'O')
    c.rect(x+5,41,8,8,'W');c.rect(x+19,43,20,5,'O');c.rect(x+31,48,5,6,'O')
    if t>.6:line(c,[(31,13),(36,19),(45,6)],'G',3)
    c.outline();return c

POSSIBILITY={
 'impossible':(frame_impossible,'A rigid square is too large to pass through a narrow opening.'),
 'likely':(frame_likely,'A container holds predominantly green balls, making a green draw likely.'),
 'independent':(frame_independent,'A person ties their own shoe without another person assisting.'),
 'indirect':(frame_indirect,'A route passes through an intermediate destination instead of going straight.'),
 'involved':(frame_involved,'Three participants actively contribute to one shared project.'),
 'included':(frame_included,'A final item joins the other items within the same package.'),
 'ideal':(frame_ideal,'A key precisely matches its lock, illustrating an ideal fit.'),
}
