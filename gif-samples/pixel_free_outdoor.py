"""Individual outdoor recreation scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_camp(f,n):
    c=Canvas();t=f/n
    c.rect(5,58,70,16,'G');poly(c,[(6,58),(29,20),(52,58)],'Y');poly(c,[(29,20),(51,25),(72,58),(52,58)],'O');poly(c,[(15,58),(29,33),(43,58)],'H');line(c,[(29,20),(29,58)],'T',2);line(c,[(29,20),(7,64)],'N',1);c.rect(6,61,3,7,'H');c.rect(59,64,14,4,'H');line(c,[(59,66),(72,60)],'T',3);d=round(4*sin(t*4*pi));poly(c,[(60,61),(57,54),(62,49+d),(65,42+d),(70,53),(73,61)],'R');poly(c,[(63,61),(61,56),(66,50+d),(70,61)],'Y');c.outline();return c


def frame_camping(f,n):
    c=Canvas();t=f/n
    # A wider campsite shows tents, a cooking pot and a camper tending the fire.
    c.rect(5,51,70,23,'G');poly(c,[(7,49),(21,21),(37,49)],'P');poly(c,[(21,21),(38,25),(49,49),(37,49)],'p');poly(c,[(14,49),(21,34),(28,49)],'D');poly(c,[(52,46),(62,26),(74,46)],'B');poly(c,[(57,46),(62,36),(67,46)],'D');c.rect(12,9,13,3,'N');c.rect(15,6,8,7,'W');c.rect(29,48,10,11,'E');c.rect(29,48,10,3,'H');c.rect(26,59,15,12,'R');line(c,[(39,61),(47,58)],'E',3);c.rect(48,64,13,5,'H');d=round(3*sin(t*6*pi));poly(c,[(49,64),(48,57),(54,50+d),(60,58),(61,64)],'O');c.rect(46,45,17,9,'D');line(c,[(48,45),(54,38),(61,45)],'N',2);c.rect(51,34-d,3,4,'W');c.outline();return c


def frame_tent(f,n):
    c=Canvas();t=f/n
    # A single large pitched tent with an opening flap and guy ropes.
    poly(c,[(7,61),(34,12),(62,61)],'G');poly(c,[(34,12),(51,19),(74,61),(62,61)],'g');poly(c,[(16,61),(34,27),(52,61)],'D');d=round(8*min(1,t*1.35));poly(c,[(34,27),(34+d,61),(52,61)],'Y');line(c,[(34,12),(5,68)],'N',1);line(c,[(51,19),(74,68)],'N',1);c.rect(5,66,3,6,'H');c.rect(72,66,3,6,'H');c.rect(8,70,65,3,'T');c.outline();return c


def frame_hike(f,n):
    c=Canvas();t=f/n
    poly(c,[(5,42),(23,11),(42,42)],'N');poly(c,[(27,42),(52,7),(75,42)],'B');poly(c,[(43,20),(52,7),(61,20),(55,18),(51,23)],'W');poly(c,[(5,74),(5,58),(75,35),(75,74)],'G');line(c,[(7,68),(73,45)],'T',5);x=18+round(31*t);y=23-round(10*t);p=round(4*sin(t*6*pi));c.rect(x,y,11,12,'E');c.rect(x-1,y-2,14,5,'Y');c.rect(x-3,y+12,15,17,'B');c.rect(x-10,y+13,9,14,'R');line(c,[(x+1,y+29),(x-4+p,y+41)],'D',5);line(c,[(x+8,y+29),(x+12-p,y+41)],'D',5);line(c,[(x+10,y+15),(x+17,y+22),(x+19,y+17)],'E',3);line(c,[(x+19,y+14),(x+16,y+41)],'H',2);c.outline();return c


def frame_fishing(f,n):
    c=Canvas();t=f/n
    c.rect(5,45,70,29,'B');c.rect(5,44,28,30,'G');c.rect(7,38,25,5,'H');c.rect(12,43,4,16,'H');c.rect(23,43,4,16,'H');c.rect(13,9,13,13,'S');c.rect(11,7,17,5,'R');c.rect(20,11,11,3,'R');c.rect(11,22,18,14,'Y');line(c,[(20,36),(27,41),(32,41)],'D',5);line(c,[(28,25),(37,28)],'S',4);line(c,[(35,30),(62,10)],'H',3);d=round(3*sin(t*2*pi));line(c,[(62,10),(65,47+d)],'N',1);c.rect(62,44+d,6,8,'R');line(c,[(57,53+d),(73,53+d)],'C',1);x=45+round(12*t);poly(c,[(x-7,65),(x,60),(x+8,64),(x,69),(x-7,65),(x-12,60),(x-12,69)],'Y');c.rect(x+3,63,2,2,'D');c.outline();return c


def frame_cycle(f,n):
    c=Canvas();t=f/n
    for x in (19,60):
        line(c,[(x+round(15*cos(a*pi/24)),56+round(15*sin(a*pi/24))) for a in range(49)],'D',3);a=t*2*pi;line(c,[(x+round(13*cos(a)),56+round(13*sin(a))),(x-round(13*cos(a)),56-round(13*sin(a)))],'N',1)
    line(c,[(19,56),(32,36),(44,56),(19,56),(49,36),(60,56)],'R',3);c.rect(27,32,12,4,'D');line(c,[(49,36),(48,28),(55,28)],'D',2);c.rect(40,8,13,13,'S');poly(c,[(36,12),(40,5),(51,5),(56,12)],'B');poly(c,[(37,20),(47,22),(35,40),(23,34)],'G');line(c,[(44,24),(49,29),(55,28)],'S',4);a=t*2*pi;px=44+round(7*cos(a));py=56+round(7*sin(a));line(c,[(33,37),(39,45),(px,py)],'D',5);c.rect(px-3,py,8,3,'W');c.rect(5,73,70,3,'N');c.outline();return c


def frame_adventure(f,n):
    c=Canvas();t=f/n
    # An explorer follows a winding trail into an unfamiliar mountain landscape.
    c.rect(5,5,70,69,'L');poly(c,[(5,38),(20,13),(37,38)],'B');poly(c,[(27,39),(51,6),(75,39)],'N');poly(c,[(43,18),(51,6),(60,18),(54,16),(50,22)],'W');poly(c,[(5,38),(75,38),(75,74),(5,74)],'G');line(c,[(18,74),(40,60),(29,50),(51,42),(58,38)],'T',8);u=min(1,t*1.35);x=21+round(23*u);y=45-round(16*u);c.rect(x-4,y,9,10,'E');c.rect(x-6,y-2,13,4,'Y');c.rect(x-6,y+10,13,17,'P');c.rect(x-8,y+12,10,11,'O');p=round(2*sin(t*6*pi));line(c,[(x-3,y+27),(x-5+p,y+35)],'D',3);line(c,[(x+3,y+27),(x+5-p,y+35)],'D',3);c.outline();return c

FREE_OUTDOOR={
 'camp':(frame_camp,'A pitched shelter and flickering campfire illustrate camping overnight outdoors.'),
 'camping':(frame_camping,'A campsite with two tents, an outdoor cooking pot and a camper depicts the leisure activity.'),
 'tent':(frame_tent,'A single pitched tent has guy ropes and an opening entrance flap.'),
 'hike':(frame_hike,'A backpacked walker climbs a mountain path using a walking pole.'),
 'fishing':(frame_fishing,'A seated angler holds a fishing rod above water containing a fish.'),
 'cycle':(frame_cycle,'A cyclist pedals a bicycle with turning wheels.'),
 'adventure':(frame_adventure,'An explorer follows a winding trail toward unfamiliar mountains.'),
}
