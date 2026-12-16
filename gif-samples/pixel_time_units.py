"""Individually authored time-unit illustrations using conventional clocks and calendars. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from math import sin,pi,cos


def frame_second(f,n):
    c=Canvas();t=f/n
    # A stopwatch emphasizes a single advancing second rather than the hour hand.
    c.rect(34,5,12,8,'D');c.rect(36,12,8,7,'N');c.rect(62,17,7,9,'N');clock(c,40,44,0,0,29);a=t*pi/30;line(c,[(40,44),(40+round(24*sin(a)),44-round(24*cos(a)))],'R',3);c.rect(23,53,34,11,'D');c.rect(27,56,4,5,'C');c.rect(29,55,2,7,'C');c.rect(37,56,2,2,'C');c.rect(37,60,2,2,'C');c.rect(43,55,7,7,'C');c.rect(45,57,3,3,'D');c.outline();return c


def frame_minute(f,n):
    c=Canvas();t=f/n
    # A red second hand completes a revolution; the minute hand advances one tick.
    clock(c,40,39,12,t,32);a=t*2*pi;line(c,[(40,39),(40+round(26*sin(a)),39-round(26*cos(a)))],'R',2);c.rect(10,73,60,3,'N');c.rect(10,73,max(1,round(60*t)),3,'B');c.outline();return c


def frame_hour(f,n):
    c=Canvas();t=f/n
    # A full revolution of the minute hand moves the short hand from two to three.
    clock(c,40,37,2,60*t,31);c.rect(10,72,60,4,'N');c.rect(10,72,max(1,round(60*t)),4,'Y');c.outline();return c


def frame_oclock(f,n):
    c=Canvas();t=f/n
    # The long hand remains exactly at twelve while the hour hand shows four.
    clock(c,40,42,4,0,30);d=round(2*sin(t*2*pi));poly(c,[(35,4+d),(45,4+d),(45,8+d),(49,8+d),(40,16+d),(31,8+d),(35,8+d)],'O');c.outline();return c


def frame_week(f,n):
    c=Canvas();t=f/n
    # Seven calendar columns form a single highlighted week.
    c.rect(6,9,68,61,'W');c.rect(6,9,68,13,'R');c.rect(18,5,5,12,'N');c.rect(57,5,5,12,'N');
    for i in range(7):
        x=9+i*9;c.rect(x,26,8,8,'N');c.rect(x,39,8,20,'B' if i<=int(t*7) else 'C');c.rect(x+2,43,4,5,'W')
    line(c,[(9,64),(9,68),(71,68),(71,64)],'O',2);c.outline();return c


def frame_month(f,n):
    c=Canvas();t=f/n
    # A complete calendar page displays the days of a representative 30-day month.
    c.rect(6,10,68,64,'W');c.rect(6,10,68,13,'B');c.rect(17,5,5,12,'N');c.rect(58,5,5,12,'N');k=int(t*30)
    for i in range(30):
        x=9+(i%7)*9;y=27+(i//7)*9;c.rect(x,y,7,7,'Y' if i==k else 'N');c.rect(x+2,y+2,3,3,'W')
    c.outline();return c


def frame_year(f,n):
    c=Canvas();t=f/n
    # Four seasonal quadrants surround a ring of twelve month markers.
    c.rect(5,5,34,34,'C');c.rect(41,5,34,34,'L');c.rect(5,41,34,33,'T');c.rect(41,41,34,33,'N');c.rect(19,15,4,15,'g');poly(c,[(21,24),(11,18),(12,11),(20,13)],'M');poly(c,[(21,20),(29,10),(34,14),(30,22)],'G');c.rect(54,12,13,13,'Y');line(c,[(50,31),(70,31)],'G',3);poly(c,[(10,52),(21,45),(34,53),(24,63)],'O');line(c,[(12,66),(32,47)],'H',2);line(c,[(58,48),(58,67)],'W',3);line(c,[(49,53),(67,62)],'W',3);line(c,[(49,62),(67,53)],'W',3)
    for i in range(12):
        a=i*pi/6-pi/2;x=40+round(29*cos(a));y=40+round(29*sin(a));c.rect(x-2,y-2,5,5,'R' if i==int(t*12) else 'W')
    c.outline();return c


def frame_time(f,n):
    c=Canvas();t=f/n
    # A sand-filled hourglass represents the passage of time through accumulating sand.
    c.rect(13,6,54,7,'H');c.rect(13,67,54,7,'H');poly(c,[(18,13),(62,13),(57,26),(44,40),(57,54),(62,67),(18,67),(23,54),(36,40),(23,26)],'C');line(c,[(18,13),(23,26),(36,40),(23,54),(18,67)],'N',3);line(c,[(62,13),(57,26),(44,40),(57,54),(62,67)],'N',3);u=min(1,t*1.1);y=17+round(15*u);w=max(3,round(18*(1-u)));poly(c,[(40-w,y),(40+w,y),(40,37)],'Y');h=round(16*u);poly(c,[(21,65),(40,65-h),(59,65)],'Y');c.rect(39,40+int((t*18)%12),2,7,'O');c.outline();return c

TIME_UNITS={
 'second':(frame_second,'A stopwatch highlights a single advancing second.'),
 'minute':(frame_minute,'The second hand completes one revolution as the minute hand advances.'),
 'hour':(frame_hour,'The minute hand completes one revolution while the hour hand moves from two to three.'),
 "o'clock":(frame_oclock,'The long hand points exactly to twelve while the short hand shows four.'),
 'week':(frame_week,'Seven calendar columns form one highlighted week.'),
 'month':(frame_month,'One complete calendar page contains thirty day cells.'),
 'year':(frame_year,'Four seasonal quadrants surround twelve month markers highlighted in sequence.'),
 'time':(frame_time,'An hourglass shows sand falling from its upper chamber into its lower chamber.'),
}
