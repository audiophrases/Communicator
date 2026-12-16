"""Individual exchange, handling and delivery actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_deliver(f,n):
    c=Canvas();t=f/n
    # A delivery vehicle brings a parcel to a residential doorstep.
    c.rect(43,23,31,43,'T');poly(c,[(38,23),(59,6),(78,23)],'R');c.rect(53,38,12,28,'H');c.rect(45,28,8,9,'C');c.rect(47,66,23,5,'N')
    x=5+round(14*min(1,t*1.5));c.rect(x,40,25,19,'B');poly(c,[(x+25,45),(x+34,45),(x+39,52),(x+39,60),(x+25,60)],'B');c.rect(x+28,47,6,6,'C');c.rect(x+5,58,8,8,'D');c.rect(x+28,58,8,8,'D')
    if t>.5:
        d=round(13*min(1,(t-.5)*3));c.rect(38+d,51,13,12,'Y');c.rect(43+d,51,3,12,'T')
    c.outline();return c


def frame_offer(f,n):
    c=Canvas();t=f/n
    # An outstretched hand offers an apple to another person, without requiring acceptance.
    c.rect(8,9,23,23,'S');c.rect(8,9,23,6,'A');c.rect(12,19,4,4,'K');c.rect(23,19,4,4,'K');line(c,[(14,27),(20,29),(25,27)],'K',1);c.rect(5,32,28,40,'G')
    c.rect(53,10,22,22,'E');c.rect(53,10,22,5,'h');c.rect(57,20,4,4,'K');c.rect(67,20,4,4,'K');c.rect(50,32,26,40,'P');d=round(10*min(1,t*1.5));line(c,[(29,43),(35+d,52),(40+d,45)],'S',6);x=40+d;y=35;poly(c,[(x-9,y),(x-4,y-5),(x,y-3),(x+5,y-5),(x+10,y),(x+9,y+8),(x+3,y+12),(x-4,y+12),(x-9,y+7)],'R');line(c,[(x,y-3),(x+2,y-9)],'H',2);c.rect(x+2,y-8,6,3,'G');c.outline();return c


def frame_accept(f,n):
    c=Canvas();t=f/n
    # An offered envelope moves into a receiving hand, followed by confirmation.
    poly(c,[(4,45),(19,39),(33,42),(42,49),(39,57),(24,59),(4,55)],'S');poly(c,[(76,45),(61,39),(47,42),(38,49),(41,57),(56,59),(76,55)],'E');x=18+round(27*min(1,t*1.5));c.rect(x,27,24,17,'W');line(c,[(x,27),(x+12,36),(x+23,27)],'N',2);c.rect(x+17,29,4,4,'B')
    if t>.6:line(c,[(48,14),(55,21),(69,8)],'G',4)
    c.outline();return c


def frame_refuse(f,n):
    c=Canvas();t=f/n
    # A person turns away and raises an open hand to decline an offered object.
    c.rect(47,16,25,27,'E');c.rect(47,16,25,6,'h');d=round(3*sin(t*pi));c.rect(52+d,28,4,4,'K');c.rect(63+d,28,4,4,'K');line(c,[(54,37),(65,37)],'K',2);c.rect(45,43,30,31,'B');line(c,[(49,56),(37,48),(36,34)],'E',6);c.rect(31,20,10,18,'E');c.rect(30,18,3,12,'e');c.rect(34,15,3,14,'E');c.rect(38,18,3,12,'E')
    c.rect(6,43,19,15,'Y');c.rect(13,43,5,15,'R');line(c,[(5,61),(19,55)],'S',5);line(c,[(8,15),(22,29)],'R',3);line(c,[(22,15),(8,29)],'R',3);c.outline();return c


def frame_reject(f,n):
    c=Canvas();t=f/n
    # A submitted document is returned with a clearly visible rejection mark.
    c.rect(5,16,34,52,'N');c.rect(8,19,28,46,'W');c.rect(12,24,20,5,'B');c.rect(12,34,20,2,'N');c.rect(12,40,15,2,'N');c.rect(12,46,19,2,'N');c.rect(12,52,16,2,'N');d=round(13*sin(t*pi));c.rect(39+d,24,26,36,'W');c.rect(42+d,28,20,4,'D');c.rect(42+d,36,17,2,'N');c.rect(42+d,42,18,2,'N');line(c,[(43+d,46),(59+d,58)],'R',3);line(c,[(59+d,46),(43+d,58)],'R',3);c.outline();return c


def frame_keep(f,n):
    c=Canvas();t=f/n
    # A valued photograph is stored safely inside a personal drawer.
    c.rect(8,31,64,43,'H');c.rect(12,35,56,35,'T');c.rect(16,39,48,25,'D');d=round(14*min(1,t*1.5));c.rect(27,8+d,26,25,'W');c.rect(30,11+d,20,16,'C');poly(c,[(30,27+d),(38,16+d),(50,27+d)],'G');c.rect(30,29+d,12,2,'N');h=round(18*max(0,t-.5)*2);c.rect(12,70-h,56,h,'T');c.rect(33,65-h,14,4,'Y');c.outline();return c


def frame_replace(f,n):
    c=Canvas();t=f/n
    # A depleted battery is taken out and a fresh battery occupies the same slot.
    c.rect(20,25,40,32,'D');c.rect(24,29,32,24,'N');c.rect(27,32,26,18,'K');x=29-round(23*min(1,t*2));c.rect(x,34,21,14,'N');c.rect(x+21,38,3,6,'D');c.rect(x+3,37,5,8,'R')
    if t>.25:
        d=round(34*(1-min(1,(t-.25)*2)));x=29+d;c.rect(x,34,21,14,'G');c.rect(x+21,38,3,6,'D');c.rect(x+3,37,15,8,'L')
    line(c,[(53,12),(29,12)],'O',3);poly(c,[(28,7),(28,17),(19,12)],'O');c.outline();return c


def frame_spend(f,n):
    c=Canvas();t=f/n
    # Coins leave a wallet to pay for a small purchase.
    c.rect(5,28,34,39,'H');c.rect(8,31,28,32,'T');c.rect(8,43,28,7,'H');c.rect(28,44,6,5,'Y');c.rect(49,24,24,34,'B');c.rect(52,28,18,26,'C');c.rect(52,36,18,7,'W');c.rect(57,39,8,2,'D');c.rect(46,58,30,7,'N')
    for i in range(3):
        x=15+round(40*min(1,max(0,t*1.6-i*.2)));y=18+i*5;r=5;poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'Y');c.rect(x-1,y-2,3,5,'y')
    c.outline();return c

ACTIONS_EXCHANGE_REMAINING={
 'deliver':(frame_deliver,'A delivery vehicle brings a parcel to the doorstep of a house.'),
 'offer':(frame_offer,'A person holds out an apple to another person as an offer.'),
 'accept':(frame_accept,'An offered envelope moves into a receiving hand, with a confirmation mark.'),
 'refuse':(frame_refuse,'A person declines an offered object with a raised open hand.'),
 'reject':(frame_reject,'A submitted document is returned with a rejection mark.'),
 'keep':(frame_keep,'A valued photograph is placed safely inside a personal drawer.'),
 'replace':(frame_replace,'A depleted battery is removed and a fresh battery fills its place.'),
 'spend':(frame_spend,'Money leaves a wallet to pay for a purchase, using the gastar sense.'),
}
