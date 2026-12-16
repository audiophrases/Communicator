"""Individually drawn January through June scenes. Month numbers provide exact identity; seasonal motifs are illustrative European examples. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def month_header(c,month,f,n):
    c.rect(5,5,70,23,'W');c.rect(5,5,70,5,'B');digit(c,9,13,month//10,'D',2);digit(c,17,13,month%10,'D',2)
    for i in range(12):
        x=29+(i%6)*7;y=12+(i//6)*7;c.rect(x,y,5,5,'R' if i==month-1 else 'N')
    i=month-1;x=29+(i%6)*7;y=12+(i//6)*7
    if int(f/n*4)%2==0:c.rect(x+1,y+1,3,3,'Y')


def frame_january(f,n):
    c=Canvas();t=f/n;month_header(c,1,f,n)
    # Snow gathers on the roof of a winter cabin.
    c.rect(5,31,70,43,'C');c.rect(5,63,70,11,'W');c.rect(24,49,32,19,'T');poly(c,[(18,49),(40,32),(62,49)],'H');poly(c,[(18,47),(40,31),(62,47),(56,48),(40,37),(24,48)],'W');c.rect(36,55,8,13,'D');c.rect(27,53,6,6,'Y');c.rect(47,53,6,6,'Y')
    for i in range(7):x=9+(i*11)%64;y=32+int((t*28+i*7)%29);c.rect(x,y,2,2,'W')
    c.outline();return c


def frame_february(f,n):
    c=Canvas();t=f/n;month_header(c,2,f,n)
    # A folded Valentine's card opens to reveal a heart.
    c.rect(16,35,48,37,'W');c.rect(40,35,2,37,'N');w=round(22*(1-abs(cos(t*pi))));poly(c,[(40,35),(40+w,39),(40+w,68),(40,72)],'M');poly(c,[(23,48),(23,43),(30,40),(36,45),(42,40),(49,43),(49,50),(36,64)],'R');c.rect(25,43,5,3,'L');c.outline();return c


def frame_march(f,n):
    c=Canvas();t=f/n;month_header(c,3,f,n)
    # Early spring shoots grow from soil during a rain shower.
    c.rect(5,31,70,29,'C');c.rect(5,60,70,14,'T');h=9+round(10*sin(t*pi));line(c,[(40,60),(40,60-h)],'g',4);poly(c,[(40,53),(29,45),(21,46),(30,55)],'G');poly(c,[(40,49),(48,41),(59,42),(51,51)],'G');c.rect(12,33,22,5,'N');c.rect(17,30,11,5,'N')
    for i in range(4):x=13+i*6;y=39+int((t*14+i*4)%16);line(c,[(x,y),(x-2,y+4)],'B',2)
    c.outline();return c


def frame_april(f,n):
    c=Canvas();t=f/n;month_header(c,4,f,n)
    # Spring showers fall over an open umbrella and growing flowers.
    c.rect(5,31,70,43,'C');c.rect(5,66,70,8,'G');poly(c,[(15,48),(21,39),(32,34),(40,32),(48,34),(59,39),(65,48),(53,45),(40,48),(27,45)],'Y');line(c,[(40,48),(40,68),(46,71),(49,67)],'D',2)
    for i in range(6):x=8+i*12;y=33+int((t*25+i*7)%28);line(c,[(x,y),(x-2,y+4)],'B',2)
    for x,col in ((12,'M'),(63,'R')):c.rect(x,60,2,9,'g');c.rect(x-3,57,8,5,col);c.rect(x,58,2,2,'Y')
    c.outline();return c


def frame_may(f,n):
    c=Canvas();t=f/n;month_header(c,5,f,n)
    # Blossoms and a pollinating bee illustrate late spring.
    c.rect(5,31,70,43,'L');line(c,[(12,73),(29,54),(53,38)],'H',5);line(c,[(28,56),(22,40)],'H',3);line(c,[(41,46),(61,56)],'H',3)
    for x,y in ((21,39),(43,43),(61,56),(29,54)):
        for i in range(5):a=i*pi*2/5;xx=x+round(5*cos(a));yy=y+round(5*sin(a));c.rect(xx-3,yy-3,6,6,'M')
        c.rect(x-2,y-2,5,5,'Y')
    x=48+round(11*sin(t*2*pi));y=66-round(6*abs(cos(t*2*pi)));c.rect(x-5,y-3,11,7,'Y');c.rect(x-2,y-3,3,7,'D');c.rect(x+3,y-3,2,7,'D');d=round(2*sin(t*8*pi));c.rect(x-3,y-7-d,4,5,'W');c.rect(x+2,y-7+d,4,5,'W');c.outline();return c


def frame_june(f,n):
    c=Canvas();t=f/n;month_header(c,6,f,n)
    # A sunny early-summer beach has a parasol and moving waves.
    c.rect(5,31,70,43,'C');c.rect(5,47,70,16,'B');c.rect(5,63,70,11,'Y');poly(c,[(56+round(8*cos(a*pi/12)),39+round(8*sin(a*pi/12))) for a in range(24)],'Y');line(c,[(27,49),(27,71)],'H',3);poly(c,[(8,49),(14,40),(27,36),(40,40),(46,49)],'R');poly(c,[(20,49),(27,36),(34,49)],'W');c.rect(32,66,15,4,'P')
    for i in range(3):x=7+int((t*14+i*21)%53);c.rect(x,55+i%2*4,11,2,'W')
    c.outline();return c

TIME_MONTHS_FIRST={
 'january':(frame_january,'Month 01 is selected in a twelve-month strip above a snowy winter cabin.'),
 'february':(frame_february,'Month 02 is selected above an opening Valentine card.'),
 'march':(frame_march,'Month 03 is selected above growing spring shoots and rain.'),
 'april':(frame_april,'Month 04 is selected above an umbrella, spring showers and flowers.'),
 'may':(frame_may,'Month 05 is selected above spring blossoms and a pollinating bee.'),
 'june':(frame_june,'Month 06 is selected above an early-summer beach scene.'),
}
