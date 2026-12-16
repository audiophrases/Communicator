"""Final individually authored people-reference scenes. Pronoun interpretation remains pending visual and learner review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_him(f,n):
    c=Canvas();t=f/n
    # The male recipient receives a parcel from another person.
    c.rect(6,13,23,23,'S');c.rect(6,13,23,6,'A');c.rect(21,25,4,4,'K');c.rect(4,36,27,36,'P')
    poly(c,[(51,11),(67,11),(75,19),(75,34),(67,42),(51,42),(43,34),(43,19)],'E');c.rect(47,11,24,7,'h');c.rect(51,26,4,4,'K');c.rect(65,26,4,4,'K');c.rect(45,42,29,30,'B')
    x=26+round(17*min(1,t*1.7));c.rect(x,47,19,17,'T');c.rect(x+7,47,5,17,'Y');line(c,[(27,41),(x,55)],'S',5);line(c,[(51,47),(x+18,57)],'E',5)
    poly(c,[(52,2),(64,2),(64,5),(69,5),(58,12),(47,5),(52,5)],'O');c.outline();return c


def frame_them(f,n):
    c=Canvas();t=f/n
    # A foreground narrator hands a shared object to a group of recipients.
    for i,(x,col,skin,hair) in enumerate(((15,'B','E','h'),(40,'G','S','H'),(65,'P','S','A'))):
        c.rect(x-8,8,17,18,skin);c.rect(x-8,8,17,5,hair);c.rect(x-4,17,3,3,'K');c.rect(x+3,17,3,3,'K');c.rect(x-11,26,23,29,col)
        line(c,[(x,38),(40+(i-1)*11,53)],skin,5)
    y=59-round(12*min(1,t*1.7));c.rect(24,y,32,14,'R');c.rect(37,y,6,14,'Y')
    poly(c,[(4,75),(14,63),(26,y+7),(30,y+10),(25,y+15),(17,75)],'E');poly(c,[(76,75),(66,63),(54,y+7),(50,y+10),(55,y+15),(63,75)],'E');c.outline();return c


def frame_us(f,n):
    c=Canvas();t=f/n
    # A person facing two foreground narrators offers them a shared gift.
    poly(c,[(29,5),(51,5),(59,13),(59,29),(51,37),(29,37),(21,29),(21,13)],'S');c.rect(25,5,30,7,'A');c.rect(31,20,4,4,'K');c.rect(45,20,4,4,'K');line(c,[(32,29),(40,32),(48,29)],'K',2);c.rect(25,37,30,19,'G')
    y=37+round(9*min(1,t*1.7));line(c,[(27,42),(30,y+8)],'S',5);line(c,[(53,42),(50,y+8)],'S',5);c.rect(28,y,24,17,'P');c.rect(38,y,5,17,'Y')
    poly(c,[(7,59),(24,59),(31,68),(31,76),(0,76),(0,68)],'h');poly(c,[(56,59),(73,59),(79,68),(79,76),(49,76),(49,68)],'H')
    line(c,[(22,70),(30,61)],'E',5);line(c,[(58,70),(50,61)],'S',5);c.outline();return c


def frame_their(f,n):
    c=Canvas();t=f/n
    # Two people stand beside the tent belonging to their group.
    for x,col,skin,hair in ((13,'B','E','h'),(34,'P','S','A')):
        c.rect(x-7,14,15,16,skin);c.rect(x-7,14,15,5,hair);c.rect(x-4,22,3,3,'K');c.rect(x+3,22,3,3,'K');c.rect(x-8,30,17,26,col);line(c,[(x-4,56),(x-4,72)],'D',5);line(c,[(x+4,56),(x+4,72)],'D',5)
    poly(c,[(43,68),(60,29),(77,68)],'G');poly(c,[(51,68),(60,44),(68,68)],'g');line(c,[(41,68),(77,68)],'H',3)
    d=round(4*sin(t*2*pi));line(c,[(37,9),(60+d,9),(60+d,20)],'O',2);poly(c,[(54+d,18),(60+d,27),(66+d,18)],'O');c.outline();return c


def frame_theirs(f,n):
    c=Canvas();t=f/n
    # A group selects the luggage that belongs to them from two separate sets.
    for x,col,skin in ((25,'G','E'),(48,'P','S')):
        c.rect(x-8,5,17,17,skin);c.rect(x-8,5,17,5,'H');c.rect(x-4,14,3,3,'K');c.rect(x+3,14,3,3,'K');c.rect(x-10,22,21,21,col)
    for x,col in ((8,'B'),(44,'G'),(59,'P')):
        c.rect(x,50,14,22,col);line(c,[(x+3,50),(x+3,44),(x+11,44),(x+11,50)],'D',2)
    d=round(2*sin(t*2*pi));line(c,[(40-d,41),(76,41),(76,76),(40-d,76),(40-d,41)],'O',2);line(c,[(32,32),(45,47)],'E',4);line(c,[(54,32),(63,46)],'S',4)
    c.outline();return c


def frame_ours(f,n):
    c=Canvas();t=f/n
    # Two foreground narrators claim the ball belonging to their team, contrasting another ball.
    from math import cos
    for x,y,col in ((20,26,'B'),(55,39,'G')):
        poly(c,[(x+round(14*cos(i*pi/8)),y+round(14*sin(i*pi/8))) for i in range(16)],col);line(c,[(x-10,y),(x+10,y)],'W',3);line(c,[(x,y-10),(x,y+10)],'W',3)
    d=round(4*sin(t*2*pi));line(c,[(39-d,21),(74,21),(74,58),(39-d,58),(39-d,21)],'O',2)
    poly(c,[(3,76),(3,62),(17,52),(40,44),(44,48),(39,54),(25,60),(20,76)],'E');poly(c,[(77,76),(77,62),(69,52),(66,47),(61,48),(61,55),(64,64),(64,76)],'S')
    c.rect(3,68,17,9,'B');c.rect(64,68,13,9,'P');c.outline();return c

FINAL_PEOPLE={
 'him':(frame_him,'A male recipient is explicitly highlighted while receiving a parcel.'),
 'them':(frame_them,'A narrator gives an object to a group of recipients.'),
 'us':(frame_us,'A person offers a shared gift to two foreground narrators.'),
 'their':(frame_their,'Two people stand beside their shared tent; possessive adjective.'),
 'theirs':(frame_theirs,'A group selects the luggage belonging to them; independent possessive.'),
 'ours':(frame_ours,'Two foreground narrators identify their shared team ball; independent possessive.'),
}
