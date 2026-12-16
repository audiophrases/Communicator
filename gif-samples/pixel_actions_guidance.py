"""Individually drawn guidance, encouragement and interpersonal influence. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_encourage(f,n):
    c=Canvas();t=f/n
    # A supporter cheers a hesitant runner towards the finish line.
    c.rect(5,68,70,6,'T');c.rect(65,35,3,33,'D');c.rect(65,35,10,14,'W');c.rect(65,35,5,7,'K');c.rect(70,42,5,7,'K')
    c.rect(8,17,20,20,'S');c.rect(8,17,20,5,'A');c.rect(12,26,3,3,'K');c.rect(21,26,3,3,'K');line(c,[(13,32),(18,35),(23,32)],'K',1);c.rect(6,37,24,24,'G');c.rect(9,61,7,8,'D');c.rect(20,61,7,8,'D');d=round(4*sin(t*4*pi));line(c,[(27,41),(34,31),(30+d,20)],'S',5);line(c,[(9,41),(4,30),(8,19+d)],'S',5)
    x=39+round(10*min(1,t*1.5));c.rect(x-5,33,12,13,'E');c.rect(x-5,33,12,4,'h');c.rect(x+3,39,3,3,'K');line(c,[(x,46),(x+3,56)],'B',9);line(c,[(x+2,55),(x-4+d,62),(x-8+d,67)],'D',4);line(c,[(x+2,55),(x+9-d,60),(x+13-d,66)],'D',4);c.outline();return c


def frame_support(f,n):
    c=Canvas();t=f/n
    # One person helps another climb a high step by holding their hand.
    c.rect(42,43,33,31,'T');c.rect(42,43,33,5,'G');c.rect(55,7,16,17,'E');c.rect(55,7,16,4,'h');c.rect(58,14,3,3,'K');c.rect(54,24,18,14,'B');line(c,[(59,36),(57,44)],'D',6);line(c,[(67,36),(69,44)],'D',6)
    u=min(1,t*1.4);x=19+round(13*u);y=37-round(9*u);c.rect(x-7,y,15,16,'S');c.rect(x-7,y,15,4,'H');c.rect(x+3,y+6,3,3,'K');c.rect(x-8,y+16,17,14,'P');line(c,[(x-4,y+29),(x-8,y+36)],'D',5);line(c,[(x+5,y+29),(x+10,y+36)],'D',5);line(c,[(x+7,y+20),(39,33),(47,30)],'S',5);line(c,[(55,27),(50,34),(47,30)],'E',5);c.outline();return c


def frame_protect(f,n):
    c=Canvas();t=f/n
    # A larger bird shields a small chick beneath its extended wing in the rain.
    for i,x in enumerate((8,20,34,49,65,75)):
        y=5+int((t*28+i*8)%25);line(c,[(x,y),(x-3,y+7)],'B',2)
    c.rect(5,72,70,3,'G');poly(c,[(14,49),(18,32),(30,24),(46,27),(52,38),(46,57),(32,64),(18,61)],'T');c.rect(30,26,16,17,'T');c.rect(40,31,4,4,'K');poly(c,[(46,34),(56,39),(46,42)],'Y');line(c,[(26,61),(24,72)],'H',3);line(c,[(35,62),(36,72)],'H',3)
    d=round(3*sin(t*2*pi));poly(c,[(22,37),(39,31),(59,34+d),(70,44+d),(64,50+d),(46,47),(32,51)],'H');poly(c,[(24,39),(39,34),(59,37+d),(65,43+d),(44,42)],'L');poly(c,[(51,57),(56,51),(65,51),(70,58),(67,67),(56,67),(50,63)],'Y');c.rect(63,55,3,3,'K');poly(c,[(69,57),(75,60),(69,62)],'O');c.outline();return c


def frame_advise(f,n):
    c=Canvas();t=f/n
    # One person recommends an umbrella to another before they leave in the rain.
    for x,skin,hair,shirt in ((8,'E','h','G'),(49,'S','H','P')):
        c.rect(x,39,23,23,skin);c.rect(x,39,23,6,hair);c.rect(x+5,49,4,3,'K');c.rect(x+15,49,4,3,'K');c.rect(x-2,62,27,12,shirt)
    poly(c,[(8,5),(70,5),(75,11),(75,29),(68,35),(30,35),(20,43),(20,35),(8,29)],'W');poly(c,[(14,14),(17,9),(30,9),(34,14),(32,18),(14,18)],'N')
    for i,x in enumerate((17,24,31)):y=20+int((t*7+i*2)%7);line(c,[(x,y),(x-2,y+4)],'B',1)
    poly(c,[(41,19),(45,12),(53,8),(62,12),(67,19)],'R');line(c,[(54,19),(54,29),(59,30)],'H',2);line(c,[(36,23),(42,23)],'G',2);c.outline();return c


def frame_recommend(f,n):
    c=Canvas();t=f/n
    # A reader recommends a particular book to someone looking for a new one.
    c.rect(7,9,65,26,'T');c.rect(7,32,65,5,'H')
    for i,col in enumerate(('P','G','B','O','R')):x=11+i*12;c.rect(x,12,10,20,col);c.rect(x+2,16,6,3,'W')
    d=round(13*min(1,t*1.5));c.rect(33,12+d,12,25,'B');c.rect(35,16+d,8,4,'W');c.rect(35,22+d,8,2,'C');c.rect(8,44,21,20,'S');c.rect(8,44,21,5,'A');c.rect(21,52,4,3,'K');c.rect(6,64,25,11,'G');line(c,[(28,69),(36,58),(38,40+d)],'S',5)
    if t>.35:line(c,[(52,51),(58,57),(72,43)],'G',4)
    c.outline();return c


def frame_suggest(f,n):
    c=Canvas();t=f/n
    # A speaker proposes one new possibility to a small group.
    for x,skin,hair,shirt in ((7,'S','H','B'),(32,'E','h','P'),(57,'S','A','G')):
        c.rect(x,46,16,16,skin);c.rect(x,46,16,4,hair);c.rect(x+3,53,3,3,'K');c.rect(x+10,53,3,3,'K');c.rect(x-2,62,20,12,shirt)
    poly(c,[(8,7),(51,7),(56,13),(56,33),(48,38),(24,38),(16,47),(16,38),(8,33)],'W');d=round(2*sin(t*2*pi));poly(c,[(24,15+d),(28,10+d),(38,10+d),(43,16+d),(42,22+d),(37,27+d),(29,27+d),(24,22+d)],'Y');c.rect(29,27+d,8,5,'N');c.rect(31,32+d,4,3,'D');line(c,[(32,16+d),(32,23+d)],'O',2);c.outline();return c


def frame_convince(f,n):
    c=Canvas();t=f/n
    # A listener's initial doubt changes after seeing concrete supporting evidence.
    for x,skin,hair,shirt in ((7,'S','A','G'),(49,'E','h','B')):
        c.rect(x,36,23,24,skin);c.rect(x,36,23,6,hair);c.rect(x+5,46,4,3,'K');c.rect(x+15,46,4,3,'K');c.rect(x-2,60,27,14,shirt)
    c.rect(9,7,36,23,'W');c.rect(13,21,6,6,'B');c.rect(22,16,6,11,'B');c.rect(31,11,6,16,'G');line(c,[(29,65),(37,49),(36,30)],'S',4)
    if t<.5:
        line(c,[(56,13),(61,9),(67,13),(67,18),(62,24)],'P',3);c.rect(60,27,4,3,'P');line(c,[(55,55),(66,55)],'K',2)
    else:
        line(c,[(54,18),(60,24),(72,10)],'G',4);line(c,[(55,54),(61,57),(67,54)],'K',2)
    c.outline();return c


def frame_persuade(f,n):
    c=Canvas();t=f/n
    # One person persuades a hesitant friend to join a recreational activity.
    c.rect(5,49,70,25,'G');c.rect(59,10,12,35,'W');c.rect(57,10,16,4,'D');c.rect(57,42,16,4,'D')
    for i,(x,skin,hair,shirt) in enumerate(((15,'E','h','P'),(38,'S','H','B'))):
        d=round(12*min(1,max(0,t-.4)*2)) if i==1 else 0;x=x+d;c.rect(x-6,19,14,16,skin);c.rect(x-6,19,14,4,hair);c.rect(x+3,26,3,3,'K');c.rect(x-7,35,16,19,shirt);line(c,[(x-3,53),(x-5,67)],'D',5);line(c,[(x+5,53),(x+9,67)],'D',5)
    line(c,[(23,39),(31,31),(40,32)],'E',5);x=23+round(7*sin(t*pi));y=65;poly(c,[(x+round(7*cos(a*pi/12)),y+round(7*sin(a*pi/12))) for a in range(24)],'W');c.rect(x-2,y-2,5,5,'D');c.outline();return c

ACTIONS_GUIDANCE={
 'encourage':(frame_encourage,'A cheering supporter motivates a runner to reach the finish line.'),
 'support':(frame_support,'One person helps another climb a high step by holding their hand.'),
 'protect':(frame_protect,'A bird shields its chick from falling rain beneath an extended wing.'),
 'advise':(frame_advise,'One speaker advises another to take an umbrella because it is raining.'),
 'recommend':(frame_recommend,'A reader recommends one particular book from a collection.'),
 'suggest':(frame_suggest,'A speaker introduces a possible new idea to a group.'),
 'convince':(frame_convince,'A listener changes from doubt to agreement after seeing supporting evidence.'),
 'persuade':(frame_persuade,'One person persuades a hesitant friend to join a recreational activity.'),
}
