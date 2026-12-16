"""Individual temporal prepositions and simultaneous events. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from pixel_time_relative_days import digit,calendar_card
from math import sin,pi,cos


def frame_at(f,n):
    c=Canvas();t=f/n
    # One exact appointment time is marked on a clock and a time scale.
    clock(c,40,28,3,0,23);c.rect(8,61,64,5,'N')
    for i in range(5):
        x=12+i*14;c.rect(x,58,2,11,'D');digit(c,x-1,71,i+1,'D',1)
    c.rect(37,54,8,15,'Y');d=round(2*sin(t*2*pi));poly(c,[(34,43+d),(46,43+d),(46,47+d),(50,47+d),(40,56+d),(30,47+d),(34,47+d)],'O');c.outline();return c


def frame_on(f,n):
    c=Canvas();t=f/n
    # A specific calendar date carries an appointment marker: on the fifteenth.
    c.rect(7,9,66,63,'W');c.rect(7,9,66,12,'R');c.rect(18,5,4,12,'D');c.rect(58,5,4,12,'D')
    for i in range(21):
        x=10+i%7*9;y=25+i//7*13;c.rect(x,y,7,10,'Y' if i==14 else 'N');digit(c,x+1,y+2,(i+1)%10,'D',1)
    d=round(3*sin(t*2*pi));poly(c,[(12,64+d),(20,64+d),(20,59+d),(25,59+d),(25,64+d),(33,64+d),(33,72+d),(12,72+d)],'B');line(c,[(20,59+d),(20,55+d),(25,55+d),(25,59+d)],'B',2);line(c,[(15,59),(13,56),(13,54)],'O',2);c.outline();return c


def frame_from(f,n):
    c=Canvas();t=f/n
    # The opening time of a shop establishes the start of an ongoing interval.
    c.rect(6,7,68,35,'L');c.rect(8,11,30,31,'T');c.rect(8,11,30,7,'G');c.rect(12,21,10,16,'C');c.rect(26,21,8,21,'H');clock(c,58,24,8,0,15);c.rect(7,56,66,5,'N');c.rect(21,51,4,16,'R');w=round(43*min(1,t*1.35));c.rect(25,56,w,5,'G');poly(c,[(65,51),(73,58),(65,66)],'G');c.outline();return c


def frame_until(f,n):
    c=Canvas();t=f/n
    # An activity continues up to a marked closing time, but no farther.
    c.rect(7,8,66,37,'L');clock(c,25,26,6,0,15);c.rect(49,12,19,32,'H');c.rect(52,15,13,26,'T');c.rect(60,29,3,3,'Y');c.rect(7,55,66,5,'N');w=round(45*min(1,t*1.4));c.rect(9,55,w,5,'B');c.rect(54,48,5,19,'R');line(c,[(60,69),(72,69)],'N',2);c.outline();return c


def frame_during(f,n):
    c=Canvas();t=f/n
    # Rain falls within the interval of a longer outdoor football match.
    c.rect(5,5,70,69,'L');c.rect(7,9,66,13,'G');c.rect(9,13,62,5,'g');c.rect(27,10,24,11,'C');line(c,[(27,24),(27,29),(51,29),(51,24)],'B',2);c.rect(7,35,66,36,'G');line(c,[(10,38),(70,38),(70,68),(10,68),(10,38)],'W',1);c.rect(11,46,6,15,'W');c.rect(63,46,6,15,'W');c.rect(27,33,24,6,'N');
    for i in range(5):x=27+i*5;y=41+int((t*18+i*5)%20);line(c,[(x,y),(x-2,y+5)],'B',2)
    x=20+round(37*t);c.rect(x,55,4,4,'W');c.outline();return c


def frame_meanwhile(f,n):
    c=Canvas();t=f/n
    # A pot cooks on one side while a person prepares vegetables on the other.
    c.rect(5,5,33,53,'L');c.rect(42,5,33,53,'C');c.rect(9,35,25,17,'N');c.rect(6,33,5,5,'D');c.rect(33,33,5,5,'D');c.rect(8,30,27,5,'D');c.rect(18,27,8,4,'H');c.rect(8,52,27,5,'R')
    for i in range(3):u=(t+i/3)%1;x=13+i*8;y=26-round(15*u);line(c,[(x,y),(x+2,y-4)],'N',2)
    c.rect(46,39,25,14,'T');c.rect(49,42,18,8,'O');c.rect(48,41,4,3,'G');d=round(5*abs(sin(t*4*pi)));poly(c,[(49,30-d),(66,28-d),(69,34-d),(50,37-d)],'W');c.rect(65,29-d,7,5,'H');c.rect(7,63,66,4,'N');x=7+round(59*t);c.rect(x,60,4,10,'B');c.outline();return c


def frame_period(f,n):
    c=Canvas();t=f/n
    # A bounded span between two dates is highlighted on a calendar strip.
    c.rect(5,8,70,49,'W');c.rect(5,8,70,10,'P')
    for i in range(14):
        x=8+i%7*9;y=23+i//7*15;c.rect(x,y,7,12,'B' if 3<=i<=9 else 'N');digit(c,x+2,y+3,(i+1)%10,'W',1)
    line(c,[(35,20),(35,18),(43,18)],'Y',2);c.rect(8,64,64,5,'N');c.rect(22,61,3,12,'R');c.rect(55,61,3,12,'R');x=25+round(27*t);c.rect(25,64,x-24,5,'B');c.outline();return c


def frame_previously(f,n):
    c=Canvas();t=f/n
    # A past occupation is recalled beside a contrasting present occupation.
    c.rect(5,10,31,54,'L');c.rect(44,10,31,54,'C');c.rect(12,21,17,17,'E');c.rect(12,21,17,5,'h');c.rect(9,38,23,19,'W');c.rect(18,40,5,14,'B');c.rect(51,21,17,17,'E');c.rect(51,21,17,5,'h');c.rect(48,38,23,19,'G');c.rect(50,45,19,12,'T');c.rect(54,42,11,4,'H');d=round(3*sin(t*2*pi));poly(c,[(47+d,4),(24+d,4),(24+d,2),(14+d,10),(24+d,18),(24+d,14),(47+d,14)],'O');c.rect(5,68,31,4,'Y');c.outline();return c

TIME_RELATIONSHIPS={
 'at':(frame_at,'A precise clock time is selected on an accompanying time scale.'),
 'on':(frame_on,'An appointment marker identifies a specific calendar day.'),
 'from':(frame_from,'A shop opening time marks the beginning of an ongoing interval.'),
 'until':(frame_until,'An activity continues up to a marked closing time.'),
 'during':(frame_during,'A shorter rain shower occurs within the duration of a football match.'),
 'meanwhile':(frame_meanwhile,'A pot cooks while vegetables are prepared simultaneously.'),
 'period':(frame_period,'A bounded span between two calendar dates is highlighted.'),
 'previously':(frame_previously,'A person recalls an earlier occupation beside their present occupation.'),
}
