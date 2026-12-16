"""Individual past, present and future concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit,calendar_card
from pixel_time_dayparts import clock
from math import sin,pi,cos


def frame_past(f,n):
    c=Canvas();t=f/n
    # Earlier stages of a growing tree appear in sepia snapshots behind its present state.
    for i,x in enumerate((6,30,54)):
        c.rect(x,15,20,45,'L' if i<2 else 'C');c.rect(x,50,20,10,'T' if i<2 else 'G');h=9+i*9;c.rect(x+9,50-h,3,h,'H');poly(c,[(x+10,47-h),(x+3,47-h//2),(x+17,47-h//2)],'T' if i<2 else 'G')
    c.rect(54,63,20,4,'B');line(c,[(6,64),(6,69),(50,69),(50,64)],'O',2);d=round(3*sin(t*2*pi));poly(c,[(48+d,6),(20+d,6),(20+d,3),(9+d,10),(20+d,17),(20+d,13),(48+d,13)],'Y');c.outline();return c


def frame_future(f,n):
    c=Canvas();t=f/n
    # A building under construction points toward its planned completed state.
    c.rect(5,12,30,49,'L');c.rect(45,12,30,49,'C');c.rect(5,56,30,5,'T');c.rect(45,56,30,5,'G');line(c,[(10,55),(10,22),(28,22),(28,55)],'N',3);line(c,[(10,38),(28,38)],'N',3);line(c,[(10,22),(28,38),(10,55)],'N',2);c.rect(49,31,22,25,'T');poly(c,[(46,31),(60,19),(74,31)],'R');c.rect(52,36,6,7,'B');c.rect(63,36,6,7,'B');c.rect(58,45,7,11,'H');d=round(3*sin(t*2*pi));poly(c,[(28+d,65),(48+d,65),(48+d,61),(59+d,69),(48+d,77),(48+d,73),(28+d,73)],'O');c.outline();return c


def frame_ago(f,n):
    c=Canvas();t=f/n
    # Two days back from a fixed present date, with an explicit two-day interval.
    calendar_card(c,5,32,13,'B');calendar_card(c,30,32,14);calendar_card(c,55,32,15,'R');digit(c,37,5,2,'D',3);d=round(2*sin(t*2*pi));poly(c,[(65,23+d),(16,23+d),(16,18+d),(6,27+d),(16,36+d),(16,31+d),(65,31+d)],'O');c.rect(5,63,20,4,'Y');c.outline();return c


def frame_later(f,n):
    c=Canvas();t=f/n
    # Two clocks on the same day show progression from nine to eleven.
    clock(c,20,33,9,0,15);clock(c,60,33,11,0,15);c.rect(6,56,68,6,'N');c.rect(6,56,14,6,'B');d=round(3*sin(t*2*pi));x=30+d;poly(c,[(x,29),(x+13,29),(x+13,25),(x+21,33),(x+13,41),(x+13,37),(x,37)],'O');c.rect(48,66,24,4,'Y');c.outline();return c


def frame_current(f,n):
    c=Canvas();t=f/n
    # The active edition of a magazine is highlighted among earlier editions.
    for i in range(3):
        x=6+i*24;y=19-i*3;c.rect(x,y,21,49,'W');c.rect(x,y,21,9,('N','T','B')[i]);digit(c,x+8,y+12,i+1,'D',2);c.rect(x+3,y+25,15,12,('N','L','C')[i]);c.rect(x+3,y+40,15,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(53,12+d),(53,8+d),(74,8+d),(74,12+d)],'O',2);c.rect(54,69,20,4,'Y');c.outline();return c


def frame_currently(f,n):
    c=Canvas();t=f/n
    # A person is actively reading, accompanied by a running clock.
    c.rect(16,11,21,22,'E');c.rect(16,11,21,6,'h');c.rect(21,21,4,3,'K');c.rect(29,21,4,3,'K');c.rect(12,33,29,30,'G');poly(c,[(8,43),(26,47),(30,51),(34,47),(52,43),(52,64),(34,67),(30,70),(26,67),(8,64)],'W');line(c,[(30,51),(30,69)],'N',2);c.rect(7,51,6,9,'E');c.rect(47,51,6,9,'E');clock(c,59,23,10,15+t,15);a=t*2*pi;line(c,[(59,23),(59+round(11*sin(a)),23-round(11*cos(a)))],'R',1);c.outline();return c


def frame_recent(f,n):
    c=Canvas();t=f/n
    # A newly printed photograph sits beside a substantially older faded photograph.
    c.rect(6,15,29,52,'T');c.rect(9,19,23,34,'L');poly(c,[(9,43),(19,29),(32,43),(32,53),(9,53)],'N');c.rect(45,15,29,52,'W');c.rect(48,19,23,34,'C');poly(c,[(48,43),(58,29),(71,43),(71,53),(48,53)],'G');c.rect(61,22,6,6,'Y');c.rect(51,58,17,3,'B');d=round(2*sin(t*2*pi));line(c,[(48,9+d),(70,9+d)],'O',3);c.rect(45,70,29,4,'Y');c.outline();return c


def frame_recently(f,n):
    c=Canvas();t=f/n
    # A completed event sits just behind the current position on a longer timeline.
    c.rect(6,40,68,5,'N');
    for x in (10,22,34,46,58,70):c.rect(x,37,2,11,'D')
    c.rect(61,31,5,23,'B');c.rect(50,27,9,9,'G');line(c,[(51,31),(54,34),(59,27)],'W',2);d=round(2*sin(t*2*pi));poly(c,[(63,13+d),(55,13+d),(55,9+d),(47,18+d),(55,27+d),(55,23+d),(63,23+d)],'O');line(c,[(53,58),(53,64),(63,64),(63,58)],'Y',2);c.outline();return c

TIME_PAST_PRESENT_FUTURE={
 'past':(frame_past,'Earlier sepia snapshots of a growing tree are distinguished from its present state.'),
 'future':(frame_future,'A building under construction points toward its planned completed state.'),
 'ago':(frame_ago,'A two-day backward interval is shown from a fixed current calendar date.'),
 'later':(frame_later,'Two clocks show movement toward a later time on the same day.'),
 'current':(frame_current,'The active magazine edition is highlighted among earlier editions.'),
 'currently':(frame_currently,'A person is actively reading while an accompanying clock runs.'),
 'recent':(frame_recent,'A fresh photograph is distinguished from an older faded photograph.'),
 'recently':(frame_recently,'A completed event appears a short interval before the present on a timeline.'),
}
