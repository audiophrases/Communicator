"""Individual weekday scenes with explicit Monday-first calendar positions and representative activities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def week_strip(c,day,f,n):
    # Weekday identity comes from its conventional calendar position, not its activity.
    c.rect(5,6,70,25,'W');c.rect(5,6,70,6,'R')
    for i in range(7):
        x=7+i*10;c.rect(x,15,8,13,'B' if i==day else 'N');digit(c,x+2,18,i+1,'W',1)
    x=7+day*10;d=round(2*sin(f/n*2*pi));c.rect(x,30+d,8,3,'Y')


def frame_monday(f,n):
    c=Canvas();t=f/n;week_strip(c,0,f,n)
    # Beginning of the school week: backpack and classroom doorway.
    c.rect(47,39,24,33,'T');c.rect(52,43,14,29,'D');c.rect(55,46,8,10,'C');c.rect(12,46,25,25,'B');poly(c,[(12,46),(17,39),(31,39),(37,46)],'B');line(c,[(19,40),(19,35),(29,35),(29,40)],'D',2);c.rect(17,58,15,10,'C');c.rect(35,51,4,16,'b');d=round(3*sin(t*2*pi));line(c,[(40+d,55),(45+d,55)],'O',2);c.outline();return c


def frame_tuesday(f,n):
    c=Canvas();t=f/n;week_strip(c,1,f,n)
    # A study desk with a pencil writing in an exercise book.
    c.rect(7,67,66,6,'T');poly(c,[(11,43),(35,40),(40,44),(45,40),(69,43),(69,65),(44,63),(40,67),(35,63),(11,65)],'W');line(c,[(40,44),(40,66)],'N',2)
    for y in (48,53,58):c.rect(15,y,18,1,'B');c.rect(45,y,20,1,'B')
    x=46+round(10*t);line(c,[(x,57),(x+8,40)],'Y',4);poly(c,[(x-2,59),(x+2,53),(x+4,55)],'D');c.outline();return c


def frame_wednesday(f,n):
    c=Canvas();t=f/n;week_strip(c,2,f,n)
    # Midweek activity: an open sports bag and a bouncing basketball.
    c.rect(8,51,33,19,'P');poly(c,[(8,51),(14,44),(35,44),(41,51)],'p');line(c,[(16,47),(16,39),(32,39),(32,47)],'D',3);c.rect(13,56,22,10,'M');x=57;y=60-round(13*abs(sin(t*2*pi)));poly(c,[(x+round(12*cos(a*pi/16)),y+round(12*sin(a*pi/16))) for a in range(32)],'O');line(c,[(x-11,y),(x+11,y)],'H',2);line(c,[(x,y-11),(x-4,y),(x,y+11)],'H',2);c.outline();return c


def frame_thursday(f,n):
    c=Canvas();t=f/n;week_strip(c,3,f,n)
    # A representative weekday work task: a laptop with a blinking cursor.
    c.rect(14,39,52,27,'D');c.rect(18,43,44,19,'C');c.rect(22,47,30,3,'W');c.rect(22,53,19,3,'B');c.rect(22,58,24,2,'W');poly(c,[(14,65),(66,65),(74,72),(6,72)],'N');c.rect(31,67,18,3,'D');
    if int(t*4)%2==0:c.rect(54,47,2,6,'D')
    c.outline();return c


def frame_friday(f,n):
    c=Canvas();t=f/n;week_strip(c,4,f,n)
    # The final conventional working day: a closing folder and departure from work.
    c.rect(12,48,54,23,'T');c.rect(14,44,22,6,'T');h=round(17*(1-min(1,t*1.35)));poly(c,[(12,48),(66,48),(61,48-h),(16,48-h)],'Y');c.rect(28,57,24,9,'W');line(c,[(33,61),(38,65),(47,58)],'G',2);c.outline();return c


def frame_saturday(f,n):
    c=Canvas();t=f/n;week_strip(c,5,f,n)
    # Representative weekend leisure: a picnic basket and apple.
    c.rect(8,55,64,18,'G');poly(c,[(14,49),(46,49),(42,70),(18,70)],'T');line(c,[(20,50),(20,38),(40,38),(40,50)],'H',3)
    for y in (55,61,67):c.rect(18,y,24,2,'H')
    for x in (23,30,37):c.rect(x,51,2,17,'L')
    d=round(2*sin(t*2*pi));poly(c,[(53,48+d),(59,45+d),(65,48+d),(69,56+d),(65,66+d),(56,66+d),(51,56+d)],'R');line(c,[(60,47+d),(60,42+d)],'H',2);poly(c,[(60,44+d),(67,40+d),(70,43+d)],'G');c.outline();return c


def frame_sunday(f,n):
    c=Canvas();t=f/n;week_strip(c,6,f,n)
    # Representative restful weekend activity: a reading chair and turning book page.
    c.rect(10,45,24,25,'P');c.rect(13,40,18,17,'M');c.rect(10,57,7,10,'p');c.rect(27,57,7,10,'p');c.rect(13,70,4,4,'H');c.rect(27,70,4,4,'H');c.rect(45,65,25,7,'T');poly(c,[(40,48),(54,44),(58,48),(62,44),(73,48),(73,64),(61,62),(58,65),(54,62),(40,64)],'W');line(c,[(58,48),(58,64)],'N',2);w=round(12*abs(cos(t*pi)));poly(c,[(58,48),(58+w,43),(58+w,58),(58,64)],'L');c.outline();return c

TIME_WEEKDAYS={
 'monday':(frame_monday,'The first day of a Monday-first week is highlighted above a school backpack.'),
 'tuesday':(frame_tuesday,'The second day of a Monday-first week is highlighted above a writing activity.'),
 'wednesday':(frame_wednesday,'The third day of a Monday-first week is highlighted above a sports activity.'),
 'thursday':(frame_thursday,'The fourth day of a Monday-first week is highlighted above a laptop work task.'),
 'friday':(frame_friday,'The fifth day of a Monday-first week is highlighted above a completed work folder.'),
 'saturday':(frame_saturday,'The sixth day of a Monday-first week is highlighted above picnic equipment.'),
 'sunday':(frame_sunday,'The seventh day of a Monday-first week is highlighted above a reading chair and book.'),
}
