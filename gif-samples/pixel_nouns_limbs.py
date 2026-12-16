"""Arm, hand and finger: distinguish whole limbs from their component parts."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_arm(f,n):
    t=f/n;c=Canvas()
    # Upper arm and forearm remain anatomically connected at the elbow.
    c.rect(8,10,19,24,'B');c.rect(8,30,19,5,'b')
    poly(c,[(12,35),(25,35),(39,53),(35,65),(24,63),(12,44)],'S')
    d=round(8*sin(t*2*pi))
    poly(c,[(32,51),(40,53),(60,25+d),(69,29+d),(48,65),(35,67),(28,60)],'S')
    poly(c,[(60,25+d),(59,16+d),(65,10+d),(72,13+d),(75,21+d),(69,30+d)],'S')
    line(c,[(17,41),(30,58),(38,60),(64,30+d)],'s',3)
    c.outline();return c


def frame_hand(f,n):
    t=f/n;c=Canvas()
    d=round(2*sin(t*2*pi))
    # Open palm with four distinct fingers and an opposing thumb.
    poly(c,[(26,74),(26,60),(18,50),(8,39),(7,32),(13,28),(20,34),(27,43),(26,15),(30,10),(35,13),(37,35),(38,7),(43,4),(48,8),(48,35),(51,11),(56,9),(60,14),(59,37),(63,23+d),(68,21+d),(72,26+d),(67,49),(61,59),(58,74)],'S')
    line(c,[(28,45),(35,48),(42,45)],'s',3)
    line(c,[(50,44),(46,53),(36,58)],'s',3)
    line(c,[(29,65),(55,65)],'E',2)
    c.outline();return c


def frame_finger(f,n):
    t=f/n;c=Canvas()
    # Open hand viewed from the back; highlight the index beside the thumb.
    poly(c,[(26,75),(26,60),(17,51),(8,40),(7,34),(13,30),(20,36),(27,44),(25,23),(28,19),(33,19),(36,23),(37,42),(39,18),(43,14),(48,18),(48,41),(51,22),(55,19),(60,23),(59,43),(63,31),(68,29),(72,34),(67,52),(61,61),(58,75)],'S')
    for x,y in ((29,23),(42,18),(53,23),(65,33)):
        c.rect(x,y,4,7,'L')
    # Persistent gold index highlight with a pulsing directional pointer.
    poly(c,[(27,22),(30,19),(33,21),(35,25),(36,41),(28,41)],'Y')
    c.rect(29,23,4,7,'L')
    line(c,[(29,33),(34,33)],'y',2)
    yy=round(2+3*sin(t*2*pi))
    poly(c,[(26,yy),(34,yy),(34,yy+7),(39,yy+7),(30,yy+16),(21,yy+7),(26,yy+7)],'O')
    line(c,[(29,63),(55,63)],'s',2)
    c.outline();return c


NOUNS_LIMBS={
 'arm':(frame_arm,'A connected upper arm and forearm bend gently at the elbow.'),
 'hand':(frame_hand,'An open palm with five individually recognisable digits.'),
 'finger':(frame_finger,'An open hand with its index finger highlighted in gold beneath a directional pointer.'),
}
