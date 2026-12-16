"""Individually authored relative-day and calendar concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from math import sin,pi,cos


def digit(c,x,y,v,col='D',s=2):
    glyphs=('111101101101111','010110010010111','111001111100111','111001111001111','101101111001001','111100111001111','111100111101111','111001010010010','111101111101111','111101111001111')
    for i,b in enumerate(glyphs[v]):
        if b=='1':c.rect(x+i%3*s,y+i//3*s,s,s,col)


def calendar_card(c,x,y,day,col='N'):
    c.rect(x,y,20,27,'W');c.rect(x,y,20,7,col);c.rect(x+4,y-3,3,7,'D');c.rect(x+13,y-3,3,7,'D');digit(c,x+3,y+11,day//10,'D');digit(c,x+11,y+11,day%10,'D')


def frame_today(f,n):
    c=Canvas();t=f/n
    # The current date is singled out between yesterday and tomorrow.
    calendar_card(c,5,26,14);calendar_card(c,30,26,15,'R');calendar_card(c,55,26,16);d=round(3*sin(t*2*pi));poly(c,[(35,7+d),(45,7+d),(45,15+d),(49,15+d),(40,24+d),(31,15+d),(35,15+d)],'O');c.rect(29,57,22,5,'Y');c.outline();return c


def frame_yesterday(f,n):
    c=Canvas();t=f/n
    # The date immediately preceding today's red calendar card is indicated by a backward arrow.
    calendar_card(c,5,31,14,'B');calendar_card(c,30,31,15,'R');calendar_card(c,55,31,16);d=round(4*sin(t*2*pi));poly(c,[(40+d,13),(23+d,13),(23+d,8),(10+d,19),(23+d,29),(23+d,24),(40+d,24)],'O');c.rect(5,62,20,5,'Y');c.outline();return c


def frame_tomorrow(f,n):
    c=Canvas();t=f/n
    # The following date is selected by an arrow advancing from the current date.
    calendar_card(c,5,31,14);calendar_card(c,30,31,15,'R');calendar_card(c,55,31,16,'G');d=round(4*sin(t*2*pi));poly(c,[(40+d,13),(57+d,13),(57+d,8),(70+d,19),(57+d,29),(57+d,24),(40+d,24)],'O');c.rect(55,62,20,5,'Y');c.outline();return c


def frame_weekday(f,n):
    c=Canvas();t=f/n
    # Five work or school days are highlighted within a seven-day week.
    c.rect(5,8,70,62,'W');c.rect(5,8,70,11,'B');c.rect(18,5,4,10,'D');c.rect(58,5,4,10,'D')
    for i in range(7):
        x=7+i*10;c.rect(x,23,8,13,'B' if i<5 else 'N');digit(c,x+1,24,i+1,'W',1);c.rect(x,40,8,19,'C' if i<5 else 'L')
        if i<5:c.rect(x+1,45,6,6,'D');c.rect(x+2,43,4,3,'N')
    i=min(4,int(t*5));c.rect(7+i*10,63,8,4,'Y');line(c,[(7,60),(7,64),(55,64),(55,60)],'O',1);c.outline();return c


def frame_weekend(f,n):
    c=Canvas();t=f/n
    # Saturday and Sunday are highlighted together; a leisure ball identifies the contrast.
    c.rect(5,8,70,42,'W');c.rect(5,8,70,10,'R');c.rect(18,5,4,10,'D');c.rect(58,5,4,10,'D')
    for i in range(7):
        x=7+i*10;c.rect(x,22,8,22,'G' if i>=5 else 'N');digit(c,x+1,26,i+1,'W',1)
    line(c,[(57,46),(57,50),(75,50),(75,46)],'O',2);x=60+round(5*sin(t*2*pi));y=64-round(5*abs(sin(t*4*pi)));poly(c,[(x+round(8*cos(a*pi/12)),y+round(8*sin(a*pi/12))) for a in range(24)],'Y');c.rect(x-3,y-2,5,5,'R');c.outline();return c


def frame_date(f,n):
    c=Canvas();t=f/n
    # A specific day, month and year are written on one calendar page.
    c.rect(6,10,68,64,'W');c.rect(6,10,68,14,'R');c.rect(17,5,5,13,'D');c.rect(58,5,5,13,'D');digit(c,17,30,1,'D',4);digit(c,35,30,5,'D',4);digit(c,10,55,0,'B');digit(c,18,55,6,'B');c.rect(26,54,2,12,'N');
    for i,v in enumerate((2,0,2,6)):digit(c,32+9*i,55,v,'D')
    d=round(2*sin(t*2*pi));line(c,[(13,52+d),(66,52+d)],'O',2);c.outline();return c


def frame_daily(f,n):
    c=Canvas();t=f/n
    # A daily recurring event repeats at the same hour on consecutive dates.
    for x,day in ((6,14),(30,15),(54,16)):calendar_card(c,x,11,day,'B');clock(c,x+10,56,8,0,9)
    i=min(2,int(t*3));c.rect(6+i*24,69,20,4,'Y');c.outline();return c


def frame_every_day(f,n):
    c=Canvas();t=f/n
    # A watering routine is completed on every one of seven consecutive calendar days.
    c.rect(5,5,70,31,'W');c.rect(5,5,70,7,'B');k=int(t*7)
    for i in range(7):
        x=7+i*10;c.rect(x,15,8,17,'N');digit(c,x+1,16,i+1,'D',1)
        if i<=k:line(c,[(x+1,27),(x+3,29),(x+7,24)],'G',2)
    c.rect(48,57,21,15,'T');poly(c,[(47,55),(70,55),(66,71),(51,71)],'O');line(c,[(58,55),(58,39)],'g',3);poly(c,[(58,49),(48,41),(43,42),(49,50)],'G');poly(c,[(58,45),(66,38),(72,39),(68,47)],'G');poly(c,[(9,44),(30,44),(30,62),(9,62)],'C');line(c,[(9,47),(5,47),(5,58),(9,58)],'B',3);poly(c,[(30,48),(43,41),(45,45),(30,55)],'C')
    for i in range(3):y=46+int((t*15+i*5)%9);c.rect(46+i*3,y,2,3,'B')
    c.outline();return c

TIME_RELATIVE_DAYS={
 'today':(frame_today,'The current date is highlighted between the immediately preceding and following dates.'),
 'yesterday':(frame_yesterday,'A backward arrow selects the date immediately before the current date.'),
 'tomorrow':(frame_tomorrow,'A forward arrow selects the date immediately after the current date.'),
 'weekday':(frame_weekday,'Five conventional Monday-to-Friday work or school days are highlighted.'),
 'weekend':(frame_weekend,'The last two days of a Monday-first week are highlighted beside a leisure activity.'),
 'date':(frame_date,'A calendar card displays a specific day, month and year in day-month-year order.'),
 'daily':(frame_daily,'Three consecutive calendar dates each show the same recurring clock time.'),
 'every day':(frame_every_day,'Seven consecutive days receive completion ticks for a repeated plant-watering routine.'),
}
