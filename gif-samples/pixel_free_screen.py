"""Individually authored screen entertainment and storytelling illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_cartoon(f,n):
    c=Canvas();t=f/n
    # A distinctly drawn cartoon rabbit hops within a television screen.
    c.rect(5,12,70,53,'D');c.rect(9,16,56,45,'C');c.rect(12,48,50,10,'G');c.rect(68,22,4,4,'Y');c.rect(68,31,4,4,'N');c.rect(13,65,11,5,'D');c.rect(56,65,11,5,'D');x=33+round(9*sin(t*2*pi));y=34-round(9*abs(sin(t*2*pi)));poly(c,[(x-9,y),(x-10,y-15),(x-6,y-19),(x-2,y-14),(x-1,y),(x+3,y-16),(x+8,y-18),(x+10,y-13),(x+8,y)],'W');c.rect(x-7,y-14,3,9,'M');c.rect(x+5,y-13,3,8,'M');poly(c,[(x-10,y),(x+9,y),(x+13,y+8),(x+8,y+15),(x-8,y+15),(x-13,y+7)],'W');c.rect(x-6,y+3,3,5,'D');c.rect(x+4,y+3,3,5,'D');c.rect(x-2,y+9,5,3,'M');c.rect(x-4,y+12,9,2,'H');c.outline();return c


def frame_documentary(f,n):
    c=Canvas();t=f/n
    # A nature documentary shows wildlife inside a recorded camera frame.
    c.rect(5,8,70,62,'D');c.rect(9,12,62,54,'L');c.rect(9,47,62,19,'G');poly(c,[(9,47),(23,23),(42,47)],'N');poly(c,[(32,47),(51,19),(71,47)],'B');c.rect(12,15,12,7,'R');c.rect(15,17,6,3,'W');c.rect(60,15,8,2,'W');c.rect(66,15,2,7,'W');c.rect(12,58,8,2,'W');c.rect(12,53,2,7,'W');x=26+round(12*t);poly(c,[(x,44),(x+21,44),(x+25,49),(x+20,55),(x,55),(x-4,49)],'T');c.rect(x+19,33,5,15,'T');c.rect(x+18,31,11,6,'T');c.rect(x+20,27,2,5,'H');c.rect(x+25,27,2,5,'H');c.rect(x+25,33,2,2,'D');p=round(2*sin(t*6*pi));line(c,[(x+3,54),(x+3+p,62)],'H',3);line(c,[(x+17,54),(x+17-p,62)],'H',3);c.rect(x+5,46,5,4,'H');c.rect(x+13,49,5,4,'H');c.outline();return c


def frame_episode(f,n):
    c=Canvas();t=f/n
    # One numbered installment is selected from a sequence of three video installments.
    c.rect(6,7,68,65,'D');c.rect(10,11,60,35,'C');poly(c,[(10,46),(26,26),(40,38),(53,18),(70,46)],'B');c.rect(10,49,60,3,'N');c.rect(10,49,round(60*t),3,'R')
    for i in range(3):
        x=10+i*20;c.rect(x,56,17,12,'Y' if i==1 else 'N');digit(c,x+6,59,i+1,'D',1)
    c.outline();return c


def frame_series(f,n):
    c=Canvas();t=f/n
    # Recurring fictional characters appear in three sequential television installments.
    for i in range(3):
        x=6+i*23;c.rect(x,14,21,49,'D');c.rect(x+2,17,17,34,('C','L','N')[i]);c.rect(x+4,25,5,7,'S');c.rect(x+4,25,5,2,'H');c.rect(x+3,32,7,12,'B');c.rect(x+12,28,5,7,'E');c.rect(x+12,28,5,2,'h');c.rect(x+11,35,7,9,'R');digit(c,x+9,54,i+1,'W',1)
    k=min(2,int(t*3));c.rect(6+k*23,66,21,4,'Y');c.outline();return c


def frame_programme(f,n):
    c=Canvas();t=f/n
    # A television schedule lists different programmes in successive time slots.
    c.rect(6,8,68,64,'D');c.rect(10,12,60,56,'W');c.rect(10,12,60,8,'B');k=min(2,int(t*3))
    for i in range(3):
        y=24+i*14
        if i==k:c.rect(12,y-2,56,13,'Y')
        digit(c,15,y,i+6,'D',1);c.rect(20,y+2,1,1,'D');digit(c,23,y,0,'D',1);digit(c,28,y,0,'D',1);c.rect(38,y,26,3,'B');c.rect(38,y+5,19,2,'N')
    c.outline();return c


def frame_scene(f,n):
    c=Canvas();t=f/n
    # A clapperboard opens and closes above a filmed interior scene.
    c.rect(7,32,66,41,'L');c.rect(13,42,21,25,'B');c.rect(16,45,15,13,'C');c.rect(47,51,19,15,'T');c.rect(48,66,3,6,'H');c.rect(62,66,3,6,'H');c.rect(39,44,8,10,'S');c.rect(37,54,12,16,'G');c.rect(8,20,64,15,'D');c.rect(14,24,29,3,'W');c.rect(14,29,41,2,'N');a=.5*(1+sin(t*2*pi));d=round(12*a);poly(c,[(8,20),(72,20-d),(72,13-d),(8,13)],'D');
    for i in range(6):
        x=10+i*10;y=16-round(d*(x-8)/64);line(c,[(x,y+3),(x+5,y-3)],'W',3)
    c.outline();return c


def frame_plot(f,n):
    c=Canvas();t=f/n
    # Three connected story panels convey a beginning, conflict and resolution.
    for i in range(3):
        x=6+i*24;c.rect(x,13,20,47,'W');c.rect(x+2,16,16,31,('C','N','L')[i]);c.rect(x+7,24,6,7,'S');c.rect(x+6,31,8,12,'B');digit(c,x+9,51,i+1,'D',1)
    c.rect(21,37,4,5,'Y');poly(c,[(35,20),(44,20),(40,29),(47,29),(37,43),(40,32),(34,32)],'R');line(c,[(56,36),(60,40),(68,30)],'G',3);k=min(2,int(t*3));line(c,[(7+k*24,64),(25+k*24,64)],'O',3);line(c,[(25,67),(31,67)],'N',2);line(c,[(49,67),(55,67)],'N',2);c.outline();return c

FREE_SCREEN={
 'cartoon':(frame_cartoon,'A drawn cartoon rabbit hops inside a television screen.'),
 'documentary':(frame_documentary,'A recorded nature scene follows a wild giraffe through its habitat.'),
 'episode':(frame_episode,'One numbered video installment is selected from three available episodes.'),
 'series':(frame_series,'Three television installments feature recurring fictional characters.'),
 'programme':(frame_programme,'A television schedule displays programmes in successive time slots.'),
 'scene':(frame_scene,'A clapperboard identifies a filmed interior scene.'),
 'plot':(frame_plot,'Three sequential story panels depict a beginning, a conflict and a resolution.'),
}
