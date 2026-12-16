"""Individual time-of-day scenes, using a consistent 24-hour clock convention. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def clock(c,x,y,h,m,r=15):
    poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'W')
    for i in range(12):
        a=i*pi/6;xx=x+round((r-3)*sin(a));yy=y-round((r-3)*cos(a));c.rect(xx,yy,2,2,'D')
    a=(h%12+m/60)*pi/6;b=m*pi/30
    line(c,[(x,y),(x+round(r*.48*sin(a)),y-round(r*.48*cos(a)))],'D',3)
    line(c,[(x,y),(x+round(r*.75*sin(b)),y-round(r*.75*cos(b)))],'B',2);c.rect(x-1,y-1,3,3,'R')


def frame_morning(f,n):
    c=Canvas();t=f/n
    # Early morning sunlight enters a bedroom as an alarm clock rings at seven.
    c.rect(5,5,70,69,'L');c.rect(9,9,38,31,'C');c.rect(9,31,38,9,'G');poly(c,[(15+round(9*cos(a*pi/12)),30+round(9*sin(a*pi/12))) for a in range(24)],'Y');c.rect(9,31,38,9,'G');c.rect(26,9,3,31,'W');c.rect(9,23,38,3,'W');c.rect(7,48,42,18,'B');c.rect(7,43,8,29,'H');c.rect(13,44,15,8,'W');c.rect(47,64,5,8,'H');c.rect(51,48,24,24,'T');clock(c,63,44,7,0,11);d=round(2*sin(t*8*pi));line(c,[(49,30+d),(45,35+d)],'O',2);line(c,[(74,30-d),(77,35-d)],'O',2);c.outline();return c


def frame_midday(f,n):
    c=Canvas();t=f/n
    # At noon the sun is overhead and a vertical object casts a very short shadow.
    c.rect(5,5,70,69,'C');c.rect(5,50,70,24,'G');r=10;poly(c,[(40+round(r*cos(a*pi/16)),18+round(r*sin(a*pi/16))) for a in range(32)],'Y');d=round(2*sin(t*2*pi))
    for i in range(8):a=i*pi/4;line(c,[(40+round(13*cos(a)),18+round(13*sin(a))),(40+round((16+d)*cos(a)),18+round((16+d)*sin(a)))],'O',2)
    c.rect(19,36,5,29,'H');c.rect(19,65,11,3,'g');clock(c,59,57,12,0,14);c.outline();return c


def frame_afternoon(f,n):
    c=Canvas();t=f/n
    # Mid-afternoon sunshine, a park bench and a clock showing three o'clock.
    c.rect(5,5,70,69,'C');c.rect(5,47,70,27,'G');poly(c,[(57+round(11*cos(a*pi/16)),21+round(11*sin(a*pi/16))) for a in range(32)],'Y');c.rect(12,26,6,36,'H');d=round(2*sin(t*2*pi));poly(c,[(6,24),(12+d,12),(24+d,13),(31,25),(27,37),(8,37)],'g');c.rect(20,54,24,5,'T');c.rect(20,44,24,7,'H');c.rect(22,59,4,10,'D');c.rect(38,59,4,10,'D');poly(c,[(12,64),(18,62),(36,72),(25,72)],'g');clock(c,59,59,3,0,13);c.outline();return c


def frame_evening(f,n):
    c=Canvas();t=f/n
    # A setting sun, warm horizon and illuminated house establish early evening.
    c.rect(5,5,70,69,'P');c.rect(5,24,70,19,'M');c.rect(5,43,70,13,'O');poly(c,[(24+round(12*cos(a*pi/16)),49+round(12*sin(a*pi/16))) for a in range(32)],'Y');c.rect(5,53,70,21,'g');c.rect(11,42,29,25,'T');poly(c,[(7,42),(25,29),(44,42)],'D');c.rect(16,47,8,9,'Y');c.rect(28,48,8,9,'Y');c.rect(23,58,8,9,'H');d=round(2*sin(t*2*pi));c.rect(17,48,3+d,3,'L');clock(c,59,58,7,0,14);c.outline();return c


def frame_night(f,n):
    c=Canvas();t=f/n
    # Dark sky, crescent moon and a sleeping figure distinguish night from evening.
    c.rect(5,5,70,69,'D');r=12;poly(c,[(57+round(r*cos(a*pi/16)),23+round(r*sin(a*pi/16))) for a in range(32)],'Y');poly(c,[(62+round(11*cos(a*pi/16)),18+round(11*sin(a*pi/16))) for a in range(32)],'D');
    for i,(x,y) in enumerate(((12,12),(29,18),(43,9),(68,36),(17,33))):c.rect(x,y,3 if int(t*5+i)%5==0 else 2,2,'W')
    c.rect(8,50,63,17,'B');c.rect(8,42,6,31,'T');c.rect(14,48,20,10,'W');c.rect(19,43,14,12,'S');c.rect(19,43,5,10,'H');line(c,[(25,48),(29,48)],'K',1);c.rect(33,50,38,16,'P');c.rect(33,50,5,16,'M');c.rect(65,67,5,6,'T');c.outline();return c


def frame_midnight(f,n):
    c=Canvas();t=f/n
    # A large clock with both hands pointing to twelve appears against a midnight sky.
    c.rect(5,5,70,69,'D');poly(c,[(16+round(8*cos(a*pi/12)),16+round(8*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(20+round(7*cos(a*pi/12)),13+round(7*sin(a*pi/12))) for a in range(24)],'D');clock(c,40,44,0,0,25);a=t*2*pi;line(c,[(40,44),(40+round(18*sin(a)),44-round(18*cos(a)))],'R',1);c.rect(64,10,3,3,'W');c.rect(11,61,2,2,'W');c.outline();return c


def frame_day(f,n):
    c=Canvas();t=f/n
    # One complete day is illustrated by the sun moving across the sky and the changing light.
    u=t;col='C' if .12<u<.7 else 'P' if .7<=u<.85 or u<=.12 else 'D';c.rect(5,5,70,69,col);x=12+round(56*u);y=54-round(40*sin(u*pi));r=7;poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'Y');c.rect(5,53,70,21,'G');c.rect(29,40,23,23,'L');poly(c,[(25,40),(40,29),(56,40)],'R');c.rect(37,50,8,13,'H');c.rect(32,44,6,6,'Y' if u>.7 else 'B');c.rect(45,44,5,6,'Y' if u>.7 else 'B');c.rect(8,69,64,4,'N');c.rect(8,69,max(1,round(64*u)),4,'Y');c.outline();return c


def frame_tonight(f,n):
    c=Canvas();t=f/n
    # The current daylight scene leads to a night scene later on the same calendar day.
    c.rect(5,9,30,46,'C');c.rect(45,9,30,46,'D');c.rect(5,44,30,11,'G');c.rect(45,44,30,11,'g');poly(c,[(20+round(8*cos(a*pi/12)),25+round(8*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(59+round(9*cos(a*pi/12)),23+round(9*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(63+round(8*cos(a*pi/12)),19+round(8*sin(a*pi/12))) for a in range(24)],'D');c.rect(49,36,2,2,'W');c.rect(68,12,2,2,'W');d=round(4*sin(t*2*pi));poly(c,[(30+d,29),(42+d,29),(42+d,24),(51+d,34),(42+d,44),(42+d,39),(30+d,39)],'O');c.rect(7,59,66,14,'W');c.rect(7,59,66,4,'R');line(c,[(16,68),(63,68)],'B',2);c.rect(62,65,7,7,'Y');c.outline();return c

TIME_DAYPARTS={
 'morning':(frame_morning,'Early sunlight enters a bedroom while an alarm clock rings at seven.'),
 'midday':(frame_midday,'A high overhead sun and short shadow appear beside a clock showing noon.'),
 'afternoon':(frame_afternoon,'Afternoon sunshine illuminates a park beside a clock showing three.'),
 'evening':(frame_evening,'A setting sun and warm illuminated house appear beside a clock showing seven.'),
 'night':(frame_night,'A crescent moon and stars appear above a sleeping person.'),
 'midnight':(frame_midnight,'Both main clock hands point to twelve against a dark night sky.'),
 'day':(frame_day,'The sun travels across the sky over a house, illustrating a daily cycle.'),
 'tonight':(frame_tonight,'Daylight leads to the coming night within a single calendar-day strip.'),
}
