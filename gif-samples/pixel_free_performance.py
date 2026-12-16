"""Individually authored performance and theatre illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_dancer(f,n):
    c=Canvas();t=f/n;p=sin(t*2*pi);q=cos(t*2*pi)
    c.rect(28,9,16,16,'E');c.rect(29,6,14,7,'H');c.rect(34,3,8,7,'H');c.rect(31,25,11,15,'P');poly(c,[(31,38),(42,38),(57,49),(17,49)],'M');c.rect(22,46,29,3,'L');line(c,[(34,49),(34+round(10*p),59),(38+round(12*p),71)],'E',5);line(c,[(41,49),(45-round(9*p),59),(42-round(10*p),71)],'E',5);c.rect(34+round(12*p),70,10,4,'P');c.rect(38-round(10*p),70,10,4,'P');line(c,[(31,27),(20,21),(11,12+round(7*q))],'E',4);line(c,[(42,27),(53,18),(64,12-round(7*q))],'E',4);c.outline();return c


def frame_stage(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'D');c.rect(7,7,66,8,'R');poly(c,[(7,15),(24,15),(19,35),(13,44),(15,62),(7,62)],'R');poly(c,[(73,15),(56,15),(61,35),(67,44),(65,62),(73,62)],'R');line(c,[(12,18),(14,37),(10,60)],'r',3);line(c,[(68,18),(66,37),(70,60)],'r',3);d=round(8*sin(t*2*pi));poly(c,[(38,15),(42,15),(62+d,62),(18+d,62)],'T');c.rect(7,62,66,10,'H');c.rect(12,65,56,3,'L');c.rect(34,45,12,17,'B');c.rect(36,33,8,12,'S');c.outline();return c


def frame_act(f,n):
    c=Canvas();t=f/n
    # An actor rehearses a dramatic gesture while wearing a costume.
    c.rect(5,7,70,66,'L');c.rect(5,65,70,8,'T');c.rect(32,13,16,15,'S');c.rect(32,13,16,4,'A');c.rect(35,21,3,2,'D');c.rect(43,21,3,2,'D');c.rect(37,25,6,2,'H');poly(c,[(30,28),(50,28),(56,58),(24,58)],'P');poly(c,[(30,28),(40,35),(50,28),(48,42),(40,39),(32,42)],'W');c.rect(30,58,8,7,'D');c.rect(43,58,8,7,'D');d=round(7*sin(t*2*pi));line(c,[(30,32),(20,38),(12,26+d)],'S',5);line(c,[(50,32),(60,35),(67,23-d)],'S',5);c.rect(9,17+d,6,10,'T');c.outline();return c


def frame_perform(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'D');poly(c,[(33,5),(47,5),(69,58),(11,58)],'T');c.rect(5,58,70,5,'H');c.rect(34,16,12,13,'E');c.rect(34,16,12,4,'h');c.rect(30,29,20,19,'G');line(c,[(35,48),(30,57)],'D',4);line(c,[(45,48),(50,57)],'D',4);d=round(5*sin(t*2*pi));line(c,[(30,31),(20,24+d),(14,17+d)],'E',4);line(c,[(50,31),(60,24-d),(66,17-d)],'E',4)
    for i,x in enumerate((12,30,49,67)):
        y=67-round(2*sin(t*4*pi+i));c.rect(x-4,y-4,9,9,'S' if i%2 else 'E');c.rect(x-4,y-4,9,3,'H');c.rect(x-6,y+5,13,5,'B')
    c.outline();return c


def frame_drama(f,n):
    c=Canvas();t=f/n
    # Two actors enact a tense confrontation on a theatre stage.
    c.rect(5,5,70,69,'D');c.rect(5,65,70,9,'H');c.rect(6,5,9,60,'R');c.rect(65,5,9,60,'R');c.rect(20,14,15,16,'S');c.rect(20,14,15,5,'H');c.rect(18,30,19,24,'B');c.rect(20,54,6,11,'D');c.rect(30,54,6,11,'D');c.rect(46,14,15,16,'E');c.rect(46,14,15,5,'h');c.rect(43,30,20,24,'P');c.rect(45,54,6,11,'D');c.rect(55,54,6,11,'D');d=round(5*sin(t*2*pi));line(c,[(34,33),(40,42),(45,33+d)],'S',4);line(c,[(45,33),(39,25),(35,18-d)],'E',4);c.rect(25,24,7,2,'r');c.rect(50,24,7,3,'r');c.outline();return c


def frame_musical(f,n):
    c=Canvas();t=f/n
    # A singer and dancer share a theatrical stage with an orchestral pit.
    c.rect(5,5,70,69,'p');c.rect(5,5,7,57,'R');c.rect(68,5,7,57,'R');c.rect(7,58,66,6,'H');c.rect(18,16,12,12,'S');c.rect(18,16,12,4,'A');c.rect(16,28,16,17,'B');line(c,[(20,45),(17,57)],'D',4);line(c,[(28,45),(31,57)],'D',4);line(c,[(31,30),(36,24),(31,21)],'S',3);c.rect(30,19,7,5,'N');c.rect(47,15,12,13,'E');c.rect(47,15,12,4,'H');c.rect(49,28,9,11,'G');poly(c,[(49,38),(58,38),(66,46),(40,46)],'Y');d=round(5*sin(t*2*pi));line(c,[(50,46),(47+d,57)],'E',4);line(c,[(57,46),(61-d,57)],'E',4);line(c,[(49,30),(40,20+d)],'E',3);line(c,[(58,30),(65,19-d)],'E',3);c.rect(8,67,64,7,'D');
    for x in range(10,70,6):c.rect(x,68,5,5,'W')
    c.outline();return c


def frame_script(f,n):
    c=Canvas();t=f/n
    # A rehearsal script shows alternating speakers and highlighted dialogue.
    c.rect(9,6,62,68,'W');c.rect(16,11,48,5,'B');c.rect(16,18,28,2,'N');k=min(3,int(t*4))
    for i in range(4):
        y=25+i*11
        if i==k:c.rect(13,y-2,54,11,'Y')
        c.rect(17,y,10,3,'P' if i%2 else 'B');c.rect(30,y,32,2,'D');c.rect(30,y+4,25,2,'N')
    c.outline();return c

FREE_PERFORMANCE={
 'dancer':(frame_dancer,'A costumed dancer performs a coordinated dance movement.'),
 'stage':(frame_stage,'A raised theatre platform has curtains and a moving spotlight.'),
 'act':(frame_act,'A costumed actor rehearses a dramatic gesture.'),
 'perform':(frame_perform,'A performer presents an act under a spotlight in front of an audience.'),
 'drama':(frame_drama,'Two actors enact a tense theatrical confrontation.'),
 'musical':(frame_musical,'A singer and dancer perform together on a theatrical stage above an orchestral pit.'),
 'script':(frame_script,'A rehearsal document contains alternating speaker cues and highlighted dialogue.'),
}
