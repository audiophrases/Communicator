"""Revisions of six core concepts using previous review feedback. All remain pending review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_be(f,n):
    c=Canvas();t=f/n
    # The same person and matching descriptive state remain visible together.
    c.rect(6,9,29,60,'L');c.rect(46,9,28,60,'L');k=int(t*2)%2
    for x in (20,60):
        c.rect(x-9,19,19,23,'S');c.rect(x-9,19,19,6,'H');c.rect(x-5,29,3,3,'D');c.rect(x+3,29,3,3,'D');c.rect(x-11,42,23,22,'B')
        if k==0:line(c,[(x-5,34),(x,38),(x+5,34)],'H',2)
        else:line(c,[(x-5,38),(x,34),(x+5,38)],'H',2)
    c.rect(37,34,7,3,'D');c.rect(37,41,7,3,'D');c.outline();return c


def frame_do(f,n):
    c=Canvas();t=f/n
    # Three distinct everyday actions demonstrate the general notion of doing.
    for i,x in enumerate((6,30,54)):
        c.rect(x,8,20,61,'L');c.rect(x+5,15,11,12,'E');c.rect(x+5,15,11,4,'h');c.rect(x+3,27,15,16,('B','G','P')[i]);c.rect(x+6,43,4,10,'D');c.rect(x+12,43,4,10,'D')
    d=round(2*sin(t*4*pi));c.rect(8,42,16,4,'T');c.rect(15+d,37,8,4,'Y');line(c,[(17,31),(20,38)],'E',2);c.rect(32,43,16,4,'T');c.rect(37,37,9,6,'W');line(c,[(40,36),(45,32+d)],'H',2);line(c,[(45,32+d),(43,38)],'E',2);c.rect(56,47,16,5,'T');c.rect(59,42,10,5,'G');line(c,[(64,32),(64,39+d)],'E',3);c.rect(61,37+d,7,6,'B');k=min(2,int(t*3));c.rect(6+k*24,65,20,4,'O');c.outline();return c


def frame_very(f,n):
    c=Canvas();t=f/n
    # A moderately hot object is contrasted with the same object at a much higher temperature.
    c.rect(6,8,32,64,'L');c.rect(42,8,32,64,'L');
    for x in (22,58):
        c.rect(x-5,17,11,35,'W');poly(c,[(x-8,50),(x-8,61),(x-4,66),(x+5,66),(x+9,61),(x+9,50)],'N');c.rect(x-3,20,7,36,'N')
        h=15 if x==22 else 15+round(20*min(1,t*1.35));c.rect(x-2,56-h,5,h,'R');c.rect(x-5,54,11,9,'R')
        for y in (22,30,38,46):c.rect(x+6,y,4,2,'D')
    if t>.35:
        for i in range(3):
            x=49+i*9;line(c,[(x,13),(x+2,9),(x,5)],'O',2)
    c.outline();return c


def frame_but(f,n):
    c=Canvas();t=f/n
    # A desired outdoor game contrasts with the actual rainy conditions.
    c.rect(6,8,30,64,'L');c.rect(44,8,30,64,'N');c.rect(6,54,30,18,'G');c.rect(44,54,30,18,'T');
    poly(c,[(21+round(7*cos(a*pi/12)),20+round(7*sin(a*pi/12))) for a in range(24)],'Y');c.rect(10,31,3,23,'W');c.rect(10,31,17,3,'W');c.rect(24,31,3,23,'W');
    poly(c,[(21+round(6*cos(a*pi/12)),61+round(6*sin(a*pi/12))) for a in range(24)],'W');c.rect(19,59,5,5,'D');poly(c,[(48,24),(48,19),(53,15),(60,14),(65,19),(70,21),(70,27),(48,27)],'D');
    for i,x in enumerate((50,58,66)):
        y=31+int((t*18+i*5)%17);line(c,[(x,y),(x-2,y+5)],'B',2)
    poly(c,[(59+round(6*cos(a*pi/12)),61+round(6*sin(a*pi/12))) for a in range(24)],'W');c.rect(57,59,5,5,'D');line(c,[(40,13),(40,68)],'O',2);c.outline();return c


def frame_for(f,n):
    c=Canvas();t=f/n
    # A prepared object is designated for a recipient without depicting a transfer.
    c.rect(6,8,32,64,'L');c.rect(42,8,32,64,'L');c.rect(11,31,22,25,'B');c.rect(9,28,26,6,'b');c.rect(20,28,5,28,'Y');line(c,[(20,28),(14,22),(18,19),(22,28),(26,19),(30,22),(25,28)],'Y',2);c.rect(12,48,9,10,'W');c.rect(14,50,5,6,'P');c.rect(49,17,18,21,'E');c.rect(49,17,18,6,'h');c.rect(54,27,3,3,'D');c.rect(61,27,3,3,'D');c.rect(46,38,24,28,'G');c.rect(52,43,12,12,'W');c.rect(55,46,6,6,'P');d=round(2*sin(t*2*pi));line(c,[(22,61),(22,69),(58,69),(58,60)],'O',2);line(c,[(10-d,47-d),(22+d,47-d),(22+d,59+d),(10-d,59+d),(10-d,47-d)],'P',1);c.outline();return c


def frame_feel(f,n):
    c=Canvas();t=f/n
    # One person experiences different internal sensations, not merely affection.
    c.rect(7,8,66,65,'L');k=int(t*2)%2;c.rect(26,15,28,28,'E');c.rect(26,15,28,7,'h');c.rect(32,27,4,3,'D');c.rect(44,27,4,3,'D');c.rect(22,43,36,30,'B');line(c,[(22,48),(17,57),(29,63)],'E',5);line(c,[(58,48),(54,57),(43,59)],'E',5)
    if k==0:
        line(c,[(33,37),(40,32),(47,37)],'H',2);poly(c,[(40,47),(35,52),(39,55),(36,62),(46,54),(42,51),(45,47)],'Y');line(c,[(12,45),(8,40)],'O',2);line(c,[(14,53),(8,53)],'O',2)
    else:
        line(c,[(33,34),(40,38),(47,34)],'H',2);line(c,[(32,50),(38,54),(46,50)],'C',3);line(c,[(32,56),(38,60),(46,56)],'C',3)
    c.outline();return c

CORE_FINAL_REVISIONS={
 'be':(frame_be,'Matching portraits express the same descriptive state using a linking convention.'),
 'do':(frame_do,'Several different everyday tasks illustrate the general concept of doing.'),
 'very':(frame_very,'The same temperature scale shows moderate versus intensified heat.'),
 'but':(frame_but,'A desired outdoor activity contrasts with actual rainy conditions.'),
 'for':(frame_for,'Matching identifiers designate an intended recipient without transferring the object.'),
 'feel':(frame_feel,'One person experiences contrasting internal sensations.'),
}
