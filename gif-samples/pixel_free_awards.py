"""Individual sporting achievement and competitive behaviour scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_winner(f,n):
    c=Canvas();t=f/n
    # The winning runner breaks a finishing ribbon ahead of another runner.
    c.rect(5,66,70,8,'R');c.rect(53,9,3,58,'N');c.rect(73,9,3,58,'N');c.rect(53,9,23,11,'W')
    for i in range(5):c.rect(54+i*4,10,3,4,'D');c.rect(56+i*4,15,2,4,'D')
    u=min(1,t*1.35);x=29+round(28*u);c.rect(x-5,24,11,12,'E');c.rect(x-5,24,11,4,'h');c.rect(x-7,36,15,16,'Y');p=round(4*sin(t*6*pi));line(c,[(x-3,52),(x-7+p,64)],'D',5);line(c,[(x+4,52),(x+8-p,64)],'D',5);line(c,[(x-6,37),(x-11,28)],'E',4);line(c,[(x+7,37),(x+11,28)],'E',4);c.rect(10,31,9,10,'S');c.rect(9,41,12,13,'B');line(c,[(12,54),(7,64)],'D',4);line(c,[(17,54),(22,64)],'D',4)
    if u<.8:line(c,[(53,42),(75,42)],'W',3)
    else:line(c,[(53,42),(58,48)],'W',3);line(c,[(75,42),(66,48)],'W',3)
    c.outline();return c


def frame_champion(f,n):
    c=Canvas();t=f/n
    # A champion wearing a medal raises a championship cup.
    c.rect(29,25,22,22,'E');c.rect(29,25,22,6,'H');c.rect(33,34,3,3,'D');c.rect(44,34,3,3,'D');line(c,[(35,41),(40,43),(45,41)],'H',2);poly(c,[(25,47),(55,47),(60,73),(20,73)],'B');line(c,[(32,47),(40,62),(48,47)],'R',3);c.rect(35,59,11,11,'Y');c.rect(38,62,5,5,'O');d=round(2*sin(t*2*pi));line(c,[(25,50),(15,29),(26,16+d)],'E',5);line(c,[(55,50),(65,29),(54,16+d)],'E',5);poly(c,[(27,5+d),(53,5+d),(50,16+d),(44,20+d),(36,20+d),(30,16+d)],'Y');line(c,[(28,8+d),(22,8+d),(24,15+d),(32,16+d)],'O',2);line(c,[(52,8+d),(58,8+d),(56,15+d),(48,16+d)],'O',2);c.rect(38,20+d,4,5,'O');c.rect(33,24+d,14,3,'Y');c.outline();return c


def frame_award(f,n):
    c=Canvas();t=f/n
    # A formal award is presented to its recipient by another person.
    for x,col,skin,hair in ((17,'D','S','H'),(63,'P','E','h')):
        c.rect(x-7,9,15,17,skin);c.rect(x-7,9,15,5,hair);c.rect(x-10,26,21,30,col);c.rect(x-7,56,6,16,'N');c.rect(x+3,56,6,16,'N')
    u=min(1,t*1.35);x=28+round(24*u);line(c,[(25,31),(30,43),(x-5,43)],'S',4);line(c,[(54,31),(49,43),(x+5,43)],'E',4);c.rect(x-10,26,20,24,'T');c.rect(x-8,28,16,20,'Y');poly(c,[(x,30),(x+3,36),(x+8,37),(x+4,41),(x+5,46),(x,43),(x-5,46),(x-4,41),(x-8,37),(x-3,36)],'O');c.outline();return c


def frame_prize(f,n):
    c=Canvas();t=f/n
    # A prize is revealed inside a competition presentation box.
    c.rect(13,42,54,30,'P');c.rect(17,46,46,22,'p');c.rect(36,42,8,30,'Y');u=min(1,t*1.35);d=round(19*u);c.rect(12,35-d,56,10,'P');c.rect(35,35-d,10,10,'Y');line(c,[(40,35-d),(27,25-d),(35,25-d),(40,35-d),(45,25-d),(53,25-d),(40,35-d)],'Y',3)
    if u>.35:
        y=49-round(18*u);poly(c,[(40,y-9),(44,y-2),(52,y),(46,y+6),(48,y+13),(40,y+9),(32,y+13),(34,y+6),(28,y),(36,y-2)],'Y');c.rect(38,y+1,4,5,'O')
    c.outline();return c


def frame_beat(f,n):
    c=Canvas();t=f/n
    # One team beats another with a final score of three to one.
    c.rect(7,7,66,34,'D');c.rect(11,11,26,26,'B');c.rect(43,11,26,26,'R');digit(c,19,15,3,'W',4);digit(c,51,15,1,'W',4);c.rect(38,23,4,3,'W')
    for x,col in ((22,'B'),(58,'R')):
        c.rect(x-5,46,11,11,'S');c.rect(x-7,57,15,15,col)
    d=round(3*sin(t*2*pi));line(c,[(15,59),(9,52-d),(7,45-d)],'S',3);line(c,[(29,59),(35,52-d),(37,45-d)],'S',3);line(c,[(51,60),(47,68)],'S',3);line(c,[(65,60),(69,68)],'S',3);c.outline();return c


def frame_competitive(f,n):
    c=Canvas();t=f/n
    # Two closely matched players strive to score more points in a table game.
    c.rect(16,43,48,25,'G');c.rect(16,43,48,3,'W');c.rect(39,40,2,28,'W');c.rect(18,68,4,5,'H');c.rect(58,68,4,5,'H');c.rect(23,7,34,20,'D');digit(c,28,10,9,'W',2);digit(c,45,10,9,'W',2);c.rect(38,14,4,2,'W')
    for x,col in ((12,'B'),(68,'R')):
        c.rect(x-5,31,11,12,'E');c.rect(x-5,31,11,4,'h');c.rect(x-7,43,15,19,col)
    p=sin(t*4*pi);x=40+round(16*p);y=44-round(5*abs(cos(t*4*pi)));c.rect(x-2,y-2,5,5,'Y');line(c,[(18,47),(25,40),(29,38)],'E',3);line(c,[(62,47),(55,40),(51,38)],'E',3);c.rect(27,34,5,8,'R');c.rect(49,34,5,8,'B');c.outline();return c

FREE_AWARDS={
 'winner':(frame_winner,'The leading runner breaks the finish ribbon ahead of another runner.'),
 'champion':(frame_champion,'A medalled champion raises a championship cup.'),
 'award':(frame_award,'A presenter hands a formal commemorative plaque to its recipient.'),
 'prize':(frame_prize,'A star-shaped prize is revealed inside a presentation box.'),
 'beat':(frame_beat,'The blue team defeats the red team by three points to one.'),
 'competitive':(frame_competitive,'Two closely matched table-game players strive to outscore each other.'),
}
