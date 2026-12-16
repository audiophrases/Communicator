"""Individually authored working hours, earnings and retirement scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_full_time(f,n):
    c=Canvas();t=f/n
    # A complete eight-hour workday runs between morning and late-afternoon clocks.
    clock(c,21,21,9,0,r=14);clock(c,59,21,17,0,r=14)
    c.rect(6,43,68,25,'N');c.rect(9,46,62,19,'W')
    k=min(8,int(t*10))
    for i in range(8):
        x=10+i*8;c.rect(x,48,6,15,'G' if i<k else 'N')
    c.rect(33,34,14,9,'H');c.rect(37,31,6,4,'T');c.rect(33,38,14,2,'T');c.outline();return c


def frame_part_time(f,n):
    c=Canvas();t=f/n
    # Only half of a standard eight-hour schedule is allocated to paid work.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,8,'B');clock(c,22,32,9,0,r=13);clock(c,58,32,13,0,r=13)
    k=min(4,int(t*6))
    for i in range(8):
        x=9+i*8;c.rect(x,53,6,16,'G' if i<k else 'N')
    c.rect(8,49,32,2,'G');c.rect(40,49,31,2,'N');c.outline();return c


def frame_shift(f,n):
    c=Canvas();t=f/n
    # Two workers exchange responsibility at a workplace between day and evening shifts.
    c.rect(5,5,70,26,'C');c.rect(40,5,35,26,'b');c.rect(15,13,12,12,'Y');poly(c,[(58,9),(54,14),(55,20),(63,23),(66,19),(59,19),(56,14)],'W');c.rect(5,31,70,4,'N');d=round(8*t)
    for i,(x,col,skin) in enumerate(((18+d,'G','S'),(62-d,'B','E'))):
        c.rect(x-6,37,13,13,skin);c.rect(x-6,37,13,4,'H');c.rect(x-9,50,19,21,col);c.rect(x+2,53,5,6,'W')
    poly(c,[(33,27),(43,27),(43,23),(50,30),(43,37),(43,33),(33,33)],'O');c.outline();return c


def frame_earn(f,n):
    c=Canvas();t=f/n
    # Completing a piece of work results in money being handed to the worker.
    c.rect(5,57,70,16,'T');c.rect(9,12,15,16,'E');c.rect(9,12,15,5,'h');c.rect(6,28,21,29,'B');c.rect(10,32,7,4,'Y');c.rect(31,35,19,22,'N');c.rect(34,38,13,15,'G');line(c,[(36,45),(39,49),(45,42)],'W',2);line(c,[(25,32),(30,40),(36,40)],'E',4);u=min(1,max(0,(t-.15)*1.5));x=63-round(24*u);c.rect(x-8,20,16,10,'G');c.rect(x-6,22,12,6,'L');c.rect(x-2,23,4,4,'g');line(c,[(72,12),(69,21),(x+8,25)],'S',5);c.outline();return c


def frame_salary(f,n):
    c=Canvas();t=f/n
    # A monthly payslip accompanies a regular wage payment.
    c.rect(7,7,42,66,'W');c.rect(7,7,42,8,'B');c.rect(12,20,32,3,'N');c.rect(12,27,19,2,'D');c.rect(35,27,9,2,'N');c.rect(12,34,21,2,'D');c.rect(35,34,9,2,'N');c.rect(12,41,20,2,'D');c.rect(35,41,9,2,'N');c.rect(11,51,34,12,'G');digit(c,14,54,1,'W',1);digit(c,20,54,5,'W',1);digit(c,26,54,0,'W',1);digit(c,32,54,0,'W',1);d=round(9*min(1,t*1.35));
    for i in range(3):
        y=49+i*6-d;c.rect(47,y,26,14,'G');c.rect(50,y+3,20,8,'L');c.rect(57,y+4,6,6,'g')
    c.outline();return c


def frame_unemployment(f,n):
    c=Canvas();t=f/n
    # Vacant workstations and a group of job seekers represent unemployment as a social condition.
    c.rect(6,7,68,30,'L');c.rect(6,7,68,5,'N')
    for x in (11,33,55):
        c.rect(x,15,14,10,'D');c.rect(x+2,17,10,6,'C');c.rect(x+5,25,4,5,'N');c.rect(x-2,30,18,5,'H')
    for i,x in enumerate((16,40,64)):
        c.rect(x-6,47,13,13,'E' if i%2 else 'S');c.rect(x-6,47,13,4,'H');c.rect(x-9,60,19,14,('B','G','P')[i]);c.rect(x-6,63,12,9,'W');c.rect(x-4,66,8,2,'N')
    k=min(2,int(t*3));x=11+k*22;line(c,[(x,14),(x+14,28)],'R',3);line(c,[(x+14,14),(x,28)],'R',3);c.outline();return c


def frame_retire(f,n):
    c=Canvas();t=f/n
    # An older worker leaves a workplace carrying their belongings at the end of a career.
    c.rect(5,8,28,48,'N');c.rect(9,12,7,9,'C');c.rect(21,12,7,9,'C');c.rect(9,25,7,9,'C');c.rect(21,25,7,9,'C');c.rect(14,39,12,17,'D');c.rect(5,70,70,4,'G');x=33+round(15*t);p=round(4*sin(t*4*pi));c.rect(x-6,19,13,14,'S');c.rect(x-6,19,13,4,'N');c.rect(x-9,33,19,20,'P');line(c,[(x-5,53),(x-5+p,62),(x-7+p,69)],'D',4);line(c,[(x+5,53),(x+5-p,62),(x+7-p,69)],'D',4);c.rect(x+6,41,18,15,'T');c.rect(x+12,36,5,7,'G');line(c,[(x+8,35),(x+15,46)],'S',4);c.outline();return c


def frame_retired(f,n):
    c=Canvas();t=f/n
    # An older person enjoys gardening, with a retirement document providing context.
    c.rect(6,7,29,25,'W');c.rect(6,7,29,5,'B');c.rect(10,16,21,2,'N');c.rect(10,21,14,2,'N');c.rect(25,24,7,6,'Y');c.rect(5,65,70,9,'G');c.rect(13,36,15,15,'S');c.rect(13,36,15,5,'N');c.rect(10,51,21,14,'P');c.rect(50,56,20,13,'T');c.rect(48,54,24,4,'H');line(c,[(60,54),(60,35)],'g',3);poly(c,[(60,42),(51,33),(48,41),(57,46)],'G');poly(c,[(60,37),(68,27),(72,33),(66,42)],'G');c.rect(57,28,7,8,'R');d=round(3*sin(t*2*pi));line(c,[(29,53),(35,46),(40,47+d)],'S',4);c.rect(37,43+d,13,11,'B');line(c,[(48,48+d),(55,42+d)],'B',3);c.rect(55,43+d,2,4,'C');c.rect(58,48+d,2,4,'C');c.outline();return c

WORK_SCHEDULES={
 'full-time':(frame_full_time,'Eight working-hour blocks fill a standard complete workday.'),
 'part-time':(frame_part_time,'Four hours are worked out of an illustrative eight-hour schedule.'),
 'shift':(frame_shift,'Two workers exchange responsibilities between day and evening shifts.'),
 'earn':(frame_earn,'A worker completes an assignment and receives money in exchange.'),
 'salary':(frame_salary,'A monthly payslip accompanies a regular wage payment.'),
 'unemployment':(frame_unemployment,'Vacant workstations and job seekers illustrate unemployment as a social condition.'),
 'retire':(frame_retire,'An older worker leaves their workplace carrying personal belongings at the end of a career.'),
 'retired':(frame_retired,'An older person pursues gardening in retirement, with a retirement document providing context.'),
}
