"""Individually authored possessive-reference scenes. Semantic distinction requires later visual and learner review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_mine(f,n):
    c=Canvas();t=f/n
    # First-person hands draw a personally owned satchel toward the viewer.
    y=19+round(12*min(1,t*1.7));c.rect(23,y,34,32,'T');c.rect(26,y+4,28,12,'H');c.rect(36,y+12,8,7,'Y');line(c,[(31,y),(31,y-7),(49,y-7),(49,y)],'H',3)
    poly(c,[(4,75),(4,57),(17,46),(26,y+20),(32,y+20),(32,y+28),(23,63),(18,75)],'S');poly(c,[(76,75),(76,57),(63,46),(54,y+20),(48,y+20),(48,y+28),(57,63),(62,75)],'S')
    c.rect(4,69,14,8,'B');c.rect(62,69,14,8,'B');c.outline();return c


def frame_his(f,n):
    c=Canvas();t=f/n
    # A male owner is associated with his own coat hanging next to him.
    poly(c,[(13,8),(33,8),(41,16),(41,31),(33,39),(13,39),(5,31),(5,16)],'E');c.rect(9,8,28,7,'h');c.rect(15,23,4,4,'K');c.rect(29,23,4,4,'K');c.rect(7,39,32,34,'G')
    poly(c,[(53,21),(63,21),(74,30),(77,47),(68,51),(65,42),(65,72),(48,72),(48,42),(45,51),(39,47),(42,30)],'B');line(c,[(53,21),(57,34),(63,21)],'b',2);line(c,[(57,34),(57,72)],'b',2)
    d=round(4*sin(t*2*pi));line(c,[(31,44),(40,49),(47+d,42)],'E',5);line(c,[(43,11),(54+d,11)],'O',3);poly(c,[(50+d,7),(59+d,11),(50+d,15)],'O')
    c.outline();return c


def frame_her(f,n):
    c=Canvas();t=f/n
    # The possessive adjective sense: a woman points toward her bicycle.
    c.rect(7,7,28,34,'A');c.rect(12,13,18,23,'S');c.rect(15,24,4,4,'K');c.rect(25,24,3,4,'K');c.rect(6,41,31,32,'P')
    for x in (43,68):
        line(c,[(x-7,59),(x-5,53),(x+5,53),(x+8,59),(x+8,67),(x+3,72),(x-4,72),(x-8,67),(x-7,59)],'D',3)
    line(c,[(43,63),(51,45),(62,63),(43,63),(55,53),(68,63)],'G',3);line(c,[(62,63),(66,43),(72,43)],'D',2);c.rect(46,43,11,3,'K')
    d=round(3*sin(t*2*pi));line(c,[(32,45),(39,40),(47+d,42)],'S',5);line(c,[(38,10),(58+d,10),(58+d,34)],'O',2);poly(c,[(52+d,30),(58+d,39),(64+d,30)],'O')
    c.outline();return c


def frame_hers(f,n):
    c=Canvas();t=f/n
    # The woman chooses the item that belongs to her from two different belongings.
    c.rect(27,4,26,29,'h');c.rect(32,9,16,19,'E');c.rect(35,18,3,3,'K');c.rect(43,18,3,3,'K');c.rect(25,33,30,17,'G')
    for x,col,sh in ((8,'B','b'),(49,'P','p')):
        c.rect(x,52,23,19,col);c.rect(x,52,23,5,sh);line(c,[(x+6,52),(x+6,47),(x+17,47),(x+17,52)],sh,2)
    d=round(3*sin(t*2*pi));line(c,[(51,37),(59,42),(61,48+d)],'E',5);line(c,[(48-d,44),(74,44),(74,75),(48-d,75),(48-d,44)],'O',2)
    c.outline();return c


def frame_your(f,n):
    c=Canvas();t=f/n
    # A narrator offers the addressee their own identifiable backpack.
    c.rect(27,6,26,23,'S');c.rect(27,6,26,7,'H');c.rect(32,18,4,4,'K');c.rect(45,18,4,4,'K');c.rect(24,29,32,25,'C')
    y=38+round(10*min(1,t*1.7));c.rect(29,y,23,25,'G');c.rect(33,y+12,15,9,'g');line(c,[(34,y),(34,y-5),(47,y-5),(47,y)],'g',2)
    line(c,[(29,33),(23,46),(30,y+8)],'S',5);line(c,[(51,33),(57,46),(51,y+8)],'S',5)
    poly(c,[(4,74),(15,60),(25,56),(29,60),(22,67),(20,74)],'E');poly(c,[(76,74),(65,60),(55,56),(51,60),(58,67),(60,74)],'E');c.outline();return c


def frame_yours(f,n):
    c=Canvas();t=f/n
    # Two mugs are contrasted; the addressee's mug is placed in front of them.
    c.rect(9,17,25,29,'B');c.rect(12,17,19,5,'b');line(c,[(34,22),(40,22),(40,36),(34,36)],'B',4)
    d=round(12*min(1,t*1.7));y=23+d;c.rect(45,y,25,29,'R');c.rect(48,y,19,5,'r');line(c,[(70,y+5),(76,y+5),(76,y+19),(70,y+19)],'R',4)
    poly(c,[(76,75),(61,75),(57,y+22),(50,y+19),(50,y+15),(56,y+14),(65,y+21),(71,y+29)],'S');line(c,[(42,y-4),(42,y+32),(74,y+32)],'O',2)
    c.outline();return c


def frame_its(f,n):
    c=Canvas();t=f/n
    # A dog is associated with its own food bowl.
    poly(c,[(9,21),(24,17),(39,23),(44,40),(36,48),(17,48),(7,38)],'T');poly(c,[(9,22),(4,16),(4,38),(11,43)],'H');poly(c,[(36,23),(44,16),(47,35),(40,41)],'H')
    c.rect(16,30,4,4,'K');c.rect(30,30,4,4,'K');c.rect(22,39,7,5,'K');c.rect(12,48,29,22,'T');c.rect(12,48,29,4,'R')
    poly(c,[(47,55),(75,55),(70,72),(52,72)],'C');c.rect(47,52,28,6,'b');c.rect(53,53,4,4,'H');c.rect(62,53,4,4,'H');c.rect(69,54,4,3,'H')
    d=round(3*sin(t*2*pi));line(c,[(41,43),(59+d,43)],'O',2);poly(c,[(55+d,38),(64+d,43),(55+d,48)],'O');c.outline();return c


def frame_our(f,n):
    c=Canvas();t=f/n
    # Two foreground narrators jointly hold a photograph of their shared home.
    c.rect(12,6,56,48,'T');c.rect(16,10,48,40,'C');c.rect(16,39,48,11,'G');c.rect(28,27,25,20,'W');poly(c,[(24,27),(40,13),(57,27)],'R');c.rect(32,31,7,8,'B');c.rect(43,34,7,13,'H')
    d=round(2*sin(t*2*pi));poly(c,[(4,75),(4,58),(14,43+d),(20,43+d),(22,49+d),(17,58),(16,75)],'E');poly(c,[(76,75),(76,58),(66,43-d),(60,43-d),(58,49-d),(63,58),(64,75)],'S');c.rect(4,69,12,8,'B');c.rect(64,69,12,8,'P')
    c.outline();return c

POSSESSIVE_PEOPLE={
 'mine':(frame_mine,'First-person hands draw a personally owned satchel toward the narrator; independent possessive.'),
 'his':(frame_his,'A man is connected to his own coat.'),
 'her':(frame_her,'A woman indicates her bicycle; possessive adjective sense in the catalog.'),
 'hers':(frame_hers,'A woman selects the bag that belongs to her; independent possessive.'),
 'your':(frame_your,'A narrator offers the addressee their own backpack.'),
 'yours':(frame_yours,'The addressee takes the mug identified as theirs; independent possessive.'),
 'its':(frame_its,'A dog is connected to its own food bowl.'),
 'our':(frame_our,'Two foreground narrators hold a picture of their shared home.'),
}
