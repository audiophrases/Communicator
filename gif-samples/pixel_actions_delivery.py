"""Sending, receiving and bringing distinguished by destination and agency."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def envelope(c,x,y):
    c.rect(x,y,24,16,'W');c.rect(x+2,y+2,20,12,'C')
    poly(c,[(x+2,y+2),(x+12,y+10),(x+22,y+2)],'W')
    line(c,[(x+2,y+14),(x+9,y+8)],'n',1)
    line(c,[(x+22,y+14),(x+15,y+8)],'n',1)


def frame_send(f,n):
    t=f/n;c=Canvas()
    # Mail leaves a sender and enters a clearly marked outgoing mailbox.
    draw_person(c,17,26,shirt='P',shirt_sh='p',hair='H',expr='happy')
    c.rect(52,43,9,31,'n');c.rect(41,27,34,27,'B');c.rect(44,30,28,5,'C');c.rect(45,40,25,5,'K')
    c.rect(69,18,3,14,'R');c.rect(63,18,9,6,'R')
    p=progress(t,.08,.72);x=round(23+24*p);y=round(47-11*p)
    if t<.72:
        line(c,[(24,43),(30,45),(x+5,y+8)],'S',5)
        envelope(c,x,y)
    else:
        line(c,[(47,10),(53,15),(64,4)],'G',3)
    poly(c,[(25,8),(25,13),(39,13),(39,17),(47,11),(39,4),(39,8)],'O')
    c.outline();return c


def frame_receive(f,n):
    t=f/n;c=Canvas()
    draw_person(c,60,27,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    p=progress(t,.08,.76);x=round(4+33*p);y=round(32+16*p)
    line(c,[(54,44),(49,53),(x+18,y+13)],'S',5)
    envelope(c,x,y)
    if t<.76:
        poly(c,[(6,11),(6,16),(24,16),(24,20),(33,13),(24,6),(24,11)],'O')
    else:
        line(c,[(51,12),(57,17),(68,6)],'G',3)
    c.outline();return c


def frame_bring(f,n):
    t=f/n;c=Canvas();ground(c)
    # A person carries an object toward a waiting recipient, not merely along a path.
    draw_person(c,66,29,shirt='P',shirt_sh='p',hair='A',girl=True,expr='happy')
    p=progress(t,.06,.7);x=round(14+22*p);s=round(7*sin(p*4*pi));y=50
    actor(c,x,y,((s//2,11),(s,22),(-s//2,11),(-s,22)),((7,-7),(12,-4),(9,-5),(17,-3)),shirt='G',shadow='g')
    bx=round(x+9+7*progress(t,.7,.9))
    c.rect(bx,40,16,15,'T');c.rect(bx+2,42,12,3,'E');c.rect(bx+6,40,4,15,'Y')
    if t>.7:line(c,[(60,46),(55,51),(bx+14,51)],'S',5)
    poly(c,[(15,4),(15,9),(43,9),(43,13),(52,6),(43,0),(43,4)],'O')
    c.outline();return c


ACTION_DELIVERY={
 'send':(frame_send,'A sender puts an envelope into an outgoing mailbox.'),
 'receive':(frame_receive,'An incoming envelope arrives in the recipient’s hands.'),
 'bring':(frame_bring,'A person carries a parcel toward a waiting recipient and presents it.'),
}
