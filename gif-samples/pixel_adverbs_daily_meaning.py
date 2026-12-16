"""Individual semantic scenes for additive, temporal and probability expressions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_also(f,n):
    c=Canvas();t=f/n
    # A second person selects the same drink as the first person.
    for x,skin,hair,col in ((20,'S','H','B'),(60,'E','h','G')):
        c.rect(x-10,9,20,20,skin);c.rect(x-10,9,20,5,hair);c.rect(x-6,19,4,4,'K');c.rect(x+3,19,4,4,'K');line(c,[(x-5,25),(x,27),(x+5,25)],'K',1);c.rect(x-12,29,24,16,col)
    for x in (20,60):
        c.rect(x-15,52,30,20,'L');c.rect(x-7,54,12,14,'B');c.rect(x-5,54,8,3,'T');line(c,[(x+5,57),(x+10,57),(x+10,63),(x+5,63)],'B',2)
    line(c,[(7,47),(12,50),(20,41)],'G',2)
    if t>.35:line(c,[(47,47),(52,50),(60,41)],'G',2)
    d=round(2*sin(t*2*pi));c.rect(36,58+d,8,3,'O');c.rect(39,55+d,3,9,'O');c.outline();return c


def frame_even(f,n):
    c=Canvas();t=f/n
    # An unexpected participant joins an otherwise ordinary group of readers.
    for i,x in enumerate((16,40,64)):
        c.rect(x-9,24,18,19,('S','E','S')[i]);c.rect(x-9,24,18,5,('H','h','N')[i]);c.rect(x-5,33,3,3,'K');c.rect(x+3,33,3,3,'K');c.rect(x-11,43,22,22,('B','G','P')[i]);poly(c,[(x-12,48),(x-2,46),(x,50),(x+2,46),(x+12,48),(x+12,59),(x,62),(x-12,59)],'W');line(c,[(x,50),(x,62)],'N',1)
    # The last reader has spectacles and a cane; a visual emphasis marks the unexpected inclusion.
    c.rect(57,32,6,6,'D');c.rect(65,32,6,6,'D');c.rect(59,34,2,2,'W');c.rect(67,34,2,2,'W');c.rect(63,34,2,2,'D');line(c,[(72,59),(75,59),(75,73)],'H',3)
    d=round(2*sin(t*2*pi));poly(c,[(64,20+d),(57,11+d),(71,11+d)],'O');c.outline();return c


def frame_ever(f,n):
    c=Canvas();t=f/n
    # A life timeline asks whether an event has occurred at any previous point.
    line(c,[(8,56),(72,56)],'D',3);poly(c,[(66,50),(76,56),(66,62)],'D')
    for x in (12,25,38,51,64):c.rect(x-2,52,5,9,'N')
    c.rect(9,65,57,3,'N');c.rect(9,62,2,9,'N');c.rect(64,62,2,9,'N')
    c.rect(28,16,24,25,'L');c.rect(33,20,14,9,'B');c.rect(35,22,10,5,'C');c.rect(35,29,4,4,'D');c.rect(43,29,4,4,'D')
    line(c,[(57,10),(62,6),(68,6),(72,10),(72,15),(65,20),(65,24)],'O',3);c.rect(64,28,3,3,'O')
    x=12+round(52*t);c.rect(x-3,46,7,5,'Y');c.outline();return c


def frame_maybe(f,n):
    c=Canvas();t=f/n
    # Two equally plausible choices remain unresolved beneath a question mark.
    c.rect(8,47,24,24,'G');line(c,[(13,58),(18,63),(27,52)],'W',3);c.rect(48,47,24,24,'R');line(c,[(54,53),(66,65)],'W',3);line(c,[(66,53),(54,65)],'W',3)
    line(c,[(27,12),(34,6),(45,6),(53,12),(53,20),(40,30),(40,36)],'B',6);c.rect(37,40,7,5,'B')
    d=round(3*sin(t*2*pi));line(c,[(40,45),(20+d,46)],'N',2);line(c,[(40,45),(60+d,46)],'N',2);c.outline();return c


def frame_probably(f,n):
    c=Canvas();t=f/n
    # A probability distribution favors one outcome while leaving another possible.
    c.rect(8,12,64,46,'N');c.rect(12,16,56,38,'W');c.rect(14,18,43,34,'G');c.rect(57,18,9,34,'R');line(c,[(24,34),(32,42),(47,25)],'W',4);line(c,[(59,30),(64,37)],'W',2);line(c,[(64,30),(59,37)],'W',2)
    d=round(2*sin(t*2*pi));poly(c,[(35,60+d),(28,72+d),(42,72+d)],'O');c.outline();return c


def frame_just(f,n):
    c=Canvas();t=f/n
    # Just as 'have just finished': an action ends immediately before the present instant.
    c.rect(5,12,32,39,'T');c.rect(8,15,26,33,'W');c.rect(15,9,12,8,'D')
    for y in (22,30,38):line(c,[(11,y),(14,y+3),(19,y-2)],'G',2);c.rect(22,y,9,2,'N')
    x,y=58,32
    for r,col in ((17,'D'),(14,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    line(c,[(58,32),(58,22)],'D',2);a=-pi/2+t*.35;line(c,[(58,32),(58+round(11*cos(a)),32+round(11*sin(a)))],'R',2)
    line(c,[(8,65),(72,65)],'N',2);c.rect(50,60,4,11,'G');c.rect(57,60,4,11,'B');line(c,[(52,55),(59,55)],'O',2);c.outline();return c


def frame_still(f,n):
    c=Canvas();t=f/n
    # A person remains at the same waiting location while time advances.
    c.rect(5,64,70,10,'N');c.rect(9,46,40,5,'H');c.rect(12,51,4,13,'H');c.rect(43,51,4,13,'H');c.rect(9,37,40,6,'T')
    c.rect(20,19,17,17,'E');c.rect(20,19,17,5,'h');c.rect(24,28,3,3,'K');c.rect(31,28,3,3,'K');c.rect(18,36,21,15,'P');line(c,[(23,51),(35,52),(35,64)],'D',5);line(c,[(30,51),(42,53),(42,64)],'D',5)
    c.rect(49,6,25,25,'D');c.rect(52,9,19,19,'W');line(c,[(61,18),(61,11)],'D',2);a=t*2*pi;line(c,[(61,18),(61+round(7*cos(a)),18+round(7*sin(a)))],'R',2);c.outline();return c


def frame_really(f,n):
    c=Canvas();t=f/n
    # Really in the sense of de veritat: a questioned report is independently confirmed.
    c.rect(5,10,31,43,'N');c.rect(8,13,25,37,'W');c.rect(12,18,17,3,'B');c.rect(12,25,15,2,'D');c.rect(12,30,17,2,'D');c.rect(12,35,13,2,'D')
    line(c,[(39,31),(45,31)],'O',3);poly(c,[(43,26),(50,31),(43,36)],'O')
    x=60;y=31
    for r,col in ((14,'g'),(11,'G')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    line(c,[(53,31),(58,36),(67,25)],'W',3);d=round(2*sin(t*2*pi));line(c,[(18,60+d),(62,60+d)],'G',3);line(c,[(18,66+d),(62,66+d)],'G',3);c.outline();return c

DAILY_MEANING={
 'also':(frame_also,'A second person makes the same choice as the first: they also choose coffee.'),
 'even':(frame_even,'A highlighted unexpected participant is included among a group of readers.'),
 'ever':(frame_ever,'A question asks whether an event has happened at any point in a past timeline.'),
 'maybe':(frame_maybe,'Two equally plausible outcomes remain unresolved beneath a question mark.'),
 'probably':(frame_probably,'One outcome is substantially more likely, although an alternative remains possible.'),
 'just':(frame_just,'An action has finished immediately before the present moment, representing acabar de.'),
 'still':(frame_still,'A waiting person remains in place while the clock advances.'),
 'really':(frame_really,'A questioned report is confirmed, representing de veritat.'),
}
