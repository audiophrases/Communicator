"""Individual action scenes for remaining everyday verbs. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_wake(f,n):
    c=Canvas();t=f/n
    # Close view of a sleeper opening their eyes on a pillow.
    c.rect(8,12,64,61,'B');c.rect(12,16,56,40,'W');c.rect(22,21,36,32,'S');poly(c,[(22,22),(25,15),(49,15),(58,22),(54,30),(25,29)],'H')
    if t<.35:
        line(c,[(28,35),(36,35)],'K',2);line(c,[(44,35),(52,35)],'K',2)
    else:
        c.rect(28,32,8,7,'W');c.rect(44,32,8,7,'W');c.rect(31,33,3,5,'K');c.rect(47,33,3,5,'K')
    line(c,[(34,46),(40,48),(46,46)],'K',2);c.rect(12,55,56,15,'P');line(c,[(12,57),(68,57)],'M',3)
    if t<.35:line(c,[(60,8),(70,8),(60,17),(70,17)],'D',2)
    c.outline();return c


def frame_wake_up(f,n):
    c=Canvas();t=f/n
    # The sleeper rises from a lying position to sit upright in bed.
    c.rect(6,33,9,38,'H');c.rect(6,58,68,11,'T');c.rect(12,69,6,6,'H');c.rect(62,69,6,6,'H');c.rect(15,48,57,11,'W');c.rect(16,39,22,10,'C');a=min(1,t*1.6)*pi/2;hx=47-round(24*cos(a));hy=42-round(28*sin(a));line(c,[(49,53),(hx+5,hy+14)],'B',15);c.rect(hx-9,hy-8,20,19,'E');c.rect(hx-9,hy-8,20,5,'h');c.rect(hx+3,hy,4,3,'K');poly(c,[(42,49),(70,49),(70,59),(42,59)],'P');c.outline();return c


def frame_fill(f,n):
    c=Canvas();t=f/n
    # Liquid flows into a transparent glass and its level visibly rises.
    poly(c,[(15,24),(65,24),(59,73),(21,73)],'N');poly(c,[(19,28),(61,28),(55,69),(25,69)],'W');h=round(35*min(1,t*1.3));poly(c,[(24,69-h),(56,69-h),(55,69),(25,69)],'B');line(c,[(26,69-h),(54,69-h)],'C',2);c.rect(38,13,5,21,'C');c.rect(22,5,28,8,'D');c.rect(22,5,28,3,'N');c.outline();return c


def frame_cover(f,n):
    c=Canvas();t=f/n
    # A lid descends over the contents of a bowl.
    poly(c,[(10,43),(70,43),(64,63),(52,73),(28,73),(16,63)],'B');c.rect(9,43,62,5,'b');poly(c,[(15,42),(22,34),(32,37),(43,30),(54,36),(66,42)],'G');c.rect(31,34,8,6,'R');d=round(24*(1-min(1,t*1.5)));poly(c,[(8,43-d),(14,32-d),(27,28-d),(53,28-d),(66,32-d),(72,43-d)],'N');c.rect(33,23-d,14,7,'D');line(c,[(14,39-d),(66,39-d)],'W',2);c.outline();return c


def frame_bend(f,n):
    c=Canvas();t=f/n
    # A flexible strip is bent by two hands from straight to visibly curved.
    d=round(23*sin(t*pi));pts=[(x,27+round(d*sin((x-15)*pi/50))) for x in range(15,66)];line(c,pts,'B',9);line(c,[(x,y-2) for x,y in pts],'C',2)
    poly(c,[(4,17),(15,17),(20,21),(20,33),(15,38),(4,38)],'S');poly(c,[(76,17),(65,17),(60,21),(60,33),(65,38),(76,38)],'E');line(c,[(8,23),(17,23)],'s',2);line(c,[(63,23),(72,23)],'e',2)
    if d>5:line(c,[(40,61),(40,73)],'O',3);poly(c,[(34,65),(46,65),(40,58)],'O')
    c.outline();return c


def frame_roll(f,n):
    c=Canvas();t=f/n
    # A marked ball rotates as it rolls along a flat surface.
    x=17+round(44*t);y=54;r=13;a=t*4*pi;poly(c,[(x+round(r*cos(i*pi/20)),y+round(r*sin(i*pi/20))) for i in range(40)],'O');poly(c,[(x+round(9*cos(a+i*pi/8)),y+round(9*sin(a+i*pi/8))) for i in range(5)]+[(x,y)],'R');line(c,[(x,y),(x+round(11*cos(a)),y+round(11*sin(a)))],'Y',3);line(c,[(5,69),(75,69)],'D',3);line(c,[(13,21),(64,21)],'N',3);poly(c,[(58,15),(70,21),(58,27)],'N');c.outline();return c


def frame_raise(f,n):
    c=Canvas();t=f/n
    # A standing person raises one arm overhead.
    c.rect(27,12,26,25,'S');c.rect(27,12,26,6,'A');c.rect(32,23,4,4,'K');c.rect(44,23,4,4,'K');line(c,[(34,31),(40,34),(46,31)],'K',2);poly(c,[(30,37),(50,37),(55,47),(53,62),(27,62),(25,47)],'G');c.rect(29,62,9,12,'D');c.rect(42,62,9,12,'D');line(c,[(27,42),(20,53),(20,63)],'S',6);a=-.2-min(1,t*1.5)*1.6;ex=54+round(11*cos(a));ey=43+round(11*sin(a));hx=ex+round(14*cos(a-.3));hy=ey+round(14*sin(a-.3));line(c,[(52,42),(ex,ey),(hx,hy)],'S',6);c.rect(hx-3,hy-3,7,7,'L');c.outline();return c


def frame_reach(f,n):
    c=Canvas();t=f/n
    # A person stretches towards an object on a high shelf, eventually touching it.
    c.rect(42,21,33,5,'T');c.rect(59,7,11,14,'R');c.rect(61,5,7,3,'D');c.rect(10,31,21,21,'E');c.rect(10,31,21,5,'h');c.rect(24,40,4,3,'K');poly(c,[(12,52),(29,52),(35,61),(35,74),(7,74),(7,61)],'B');d=round(15*min(1,t*1.5));line(c,[(29,56),(42,45-d//2),(49+d,30-d)],'E',6);c.rect(46+d,27-d,7,7,'S');c.outline();return c

ACTIONS_DAILY_REMAINING={
 'wake':(frame_wake,'A close-up of a sleeper whose eyes open while lying on a pillow.'),
 'wake up':(frame_wake_up,'A sleeper rises from a lying position to sit upright in bed.'),
 'fill':(frame_fill,'Water flows into a glass and the visible liquid level rises.'),
 'cover':(frame_cover,'A lid descends onto a bowl and hides its contents.'),
 'bend':(frame_bend,'Two hands bend a straight flexible strip into a curved shape.'),
 'roll':(frame_roll,'A visibly marked ball rotates while travelling across a flat surface.'),
 'raise':(frame_raise,'A person raises one arm from their side to above their head.'),
 'reach':(frame_reach,'A person stretches their arm towards an object on a high shelf.'),
}
