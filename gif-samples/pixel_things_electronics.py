"""Individually drawn electronic accessories and electrical equipment. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_phone(f,n):
    c=Canvas();t=f/n
    # A landline telephone distinguishes this general telephone concept from mobile handsets.
    poly(c,[(12,34),(68,34),(75,64),(5,64)],'B');c.rect(5,64,70,7,'b');poly(c,[(18,37),(62,37),(67,59),(13,59)],'N')
    for row in range(3):
        for col in range(4):c.rect(20+col*11,40+row*6,7,4,'W')
    d=round(2*sin(t*8*pi));poly(c,[(8,20+d),(15,12+d),(65,12+d),(72,20+d),(72,32+d),(57,32+d),(54,24+d),(26,24+d),(23,32+d),(8,32+d)],'R');c.rect(12,21+d,10,7,'r');c.rect(58,21+d,10,7,'r')
    line(c,[(71,31),(77,39),(72,43),(77,47),(72,51),(75,57)],'D',2);c.outline();return c


def frame_headphones(f,n):
    c=Canvas();t=f/n
    pts=[(40+round(28*cos(pi+a*pi/32)),39+round(29*sin(pi+a*pi/32))) for a in range(33)];line(c,pts,'D',9);line(c,pts,'B',5);line(c,[(25,13),(40,10),(55,13)],'C',3)
    c.rect(8,35,11,30,'D');c.rect(61,35,11,30,'D');poly(c,[(18,34),(29,38),(29,62),(18,67),(13,61),(13,40)],'B');poly(c,[(62,34),(51,38),(51,62),(62,67),(67,61),(67,40)],'B');c.rect(24,40,5,21,'N');c.rect(51,40,5,21,'N')
    d=round(3*sin(t*2*pi));line(c,[(61,66),(64,72+d),(73,72+d)],'D',2);c.rect(72,70+d,5,3,'N');c.outline();return c


def frame_battery(f,n):
    c=Canvas();t=f/n
    c.rect(32,5,16,7,'N');poly(c,[(21,12),(59,12),(63,17),(63,69),(59,74),(21,74),(17,69),(17,17)],'D');c.rect(22,17,36,52,'N');c.rect(25,20,30,46,'W')
    h=10+round(35*min(1,t*1.6));c.rect(27,65-h,26,h,'G');c.rect(27,65-h,26,3,'Y');c.rect(38,23,4,12,'D');c.rect(34,27,12,4,'D');c.rect(34,57,12,4,'D');c.outline();return c


def frame_charger(f,n):
    c=Canvas();t=f/n
    c.rect(9,8,29,30,'W');c.rect(6,12,6,22,'N');c.rect(15,38,5,12,'D');c.rect(27,38,5,12,'D');c.rect(34,18,6,10,'N');line(c,[(40,23),(52,23),(61,32),(61,45),(54,51),(37,51),(29,59),(29,64)],'D',4);c.rect(23,61,12,8,'N');c.rect(26,69,6,6,'D')
    pts=[(42,23),(49,23),(56,28),(61,36),(61,44),(54,51),(43,51),(34,55),(29,61)];i=min(8,int(t*9));x,y=pts[i];c.rect(x-1,y-1,3,3,'Y');c.outline();return c


def frame_electricity(f,n):
    c=Canvas();t=f/n
    # Electrical current travels around a closed circuit and illuminates a bulb.
    c.rect(7,48,25,17,'B');c.rect(10,51,19,11,'C');c.rect(13,44,5,5,'D');c.rect(23,44,5,5,'D');line(c,[(15,44),(15,13),(51,13),(51,22)],'D',3);line(c,[(25,44),(25,72),(68,72),(68,48),(56,48)],'D',3)
    poly(c,[(43,24),(49,19),(60,19),(66,25),(68,34),(63,42),(59,47),(47,47),(43,42),(39,34)],'Y');c.rect(47,46,12,7,'N');c.rect(49,54,8,4,'D');line(c,[(48,37),(53,30),(58,37)],'H',2)
    pts=[(15,42),(15,28),(15,14),(30,13),(43,13),(51,20),(64,35),(63,48),(68,60),(68,72),(48,72),(28,72),(25,55)];x,y=pts[min(len(pts)-1,int(t*len(pts)))];c.rect(x-2,y-2,5,5,'O');c.outline();return c


def frame_switch(f,n):
    c=Canvas();t=f/n
    c.rect(11,7,58,66,'N');c.rect(15,11,50,58,'W');c.rect(19,15,42,50,'L');c.rect(26,20,28,40,'D');on=t>=.5
    poly(c,[(29,23),(51,23),(51,42 if on else 53),(29,36 if on else 53)],'W');poly(c,[(29,36 if on else 53),(51,42 if on else 53),(51,57),(29,57)],'N');c.rect(36,26 if on else 48,8,3,'G' if on else 'R');c.rect(37,13,6,2,'D');c.rect(37,65,6,2,'D');c.outline();return c


def frame_button(f,n):
    c=Canvas();t=f/n
    # A large physical push button moves inward under a fingertip.
    c.rect(10,36,60,35,'D');c.rect(14,40,52,27,'N');poly(c,[(21,40),(30,32),(50,32),(59,40),(59,56),(50,64),(30,64),(21,56)],'D')
    d=round(5*sin(t*pi));poly(c,[(26,32+d),(32,26+d),(48,26+d),(54,32+d),(54,49),(48,55),(32,55),(26,49)],'R');c.rect(33,30+d,14,4,'M')
    poly(c,[(36,5+d),(45,5+d),(48,10+d),(48,23+d),(44,29+d),(37,29+d),(33,23+d),(33,10+d)],'S');c.rect(36,8+d,7,4,'L');c.outline();return c


def frame_radio(f,n):
    c=Canvas();t=f/n
    line(c,[(58,26),(70,5)],'N',3);c.rect(68,4,5,4,'D');c.rect(6,25,68,46,'H');c.rect(10,29,60,38,'T');c.rect(14,33,33,29,'D')
    for row in range(5):
        for col in range(6):c.rect(17+col*5,36+row*5,2,2,'N')
    c.rect(51,33,15,10,'L');c.rect(54,36,9,2,'D');d=round(4*sin(t*2*pi));c.rect(57+d,35,2,6,'R');c.rect(54,48,10,10,'D');c.rect(57,49,3,4,'W');c.outline();return c

THINGS_ELECTRONICS={
 'phone':(frame_phone,'A traditional landline telephone has a receiver, dialing keypad and coiled cable.'),
 'headphones':(frame_headphones,'Over-ear headphones have a padded headband, two ear cups and an audio cable.'),
 'battery':(frame_battery,'A cylindrical battery shows positive and negative terminals and an increasing charge level.'),
 'charger':(frame_charger,'A mains power adapter has two plug prongs, a cable and a device connector.'),
 'electricity':(frame_electricity,'Electrical current travels around a closed circuit and lights a bulb.'),
 'switch':(frame_switch,'A wall-mounted rocker switch changes between its two positions.'),
 'button':(frame_button,'A fingertip presses a physical red push button.'),
 'radio':(frame_radio,'A portable radio has an antenna, speaker grille, tuning display and control knob.'),
}
