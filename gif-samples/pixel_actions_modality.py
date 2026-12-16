"""Individual modal verb concepts, using contrasting possibilities and obligations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cannot(f,n):
    c=Canvas();t=f/n
    # A person attempts to reach an object that is physically out of reach.
    c.rect(43,15,32,6,'H');c.rect(53,5,14,10,'R');c.rect(45,21,5,53,'T');d=round(4*abs(sin(t*4*pi)));c.rect(14,32-d,19,21,'E');c.rect(14,32-d,19,5,'h');c.rect(26,41-d,4,3,'K');c.rect(12,53-d,23,13,'B');line(c,[(18,66-d),(16,74)],'D',5);line(c,[(30,66-d),(33,74)],'D',5);line(c,[(31,55-d),(38,37-d),(40,25-d)],'E',5);line(c,[(8,9),(23,24)],'R',4);line(c,[(23,9),(8,24)],'R',4);c.outline();return c


def frame_could(f,n):
    c=Canvas();t=f/n
    # A person sees a reachable alternative route across a small gap.
    c.rect(5,59,25,15,'T');c.rect(51,59,24,15,'T');c.rect(30,59,21,15,'C');c.rect(11,25,15,17,'S');c.rect(11,25,15,4,'H');c.rect(21,32,3,3,'K');c.rect(9,42,19,11,'G');line(c,[(14,53),(13,59)],'D',4);line(c,[(23,53),(26,59)],'D',4);c.rect(26,55,29,5,'H');d=round(3*sin(t*pi));line(c,[(28,40),(40,29-d),(54,40)],'O',2);poly(c,[(48,39),(57,43),(56,34)],'O');c.rect(57,33,12,17,'Y');c.rect(57,38,12,4,'O');c.outline();return c


def frame_might(f,n):
    c=Canvas();t=f/n
    # Uncertain weather alternates between sunshine and possible rain.
    c.rect(5,7,70,53,'C');c.rect(5,60,70,14,'G');x=22;y=23;r=10;poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'Y');
    for i in range(8):a=i*pi/4;line(c,[(x+round(13*cos(a)),y+round(13*sin(a))),(x+round(16*cos(a)),y+round(16*sin(a)))],'O',2)
    d=round(8*sin(t*pi));poly(c,[(33-d,33),(37-d,23),(46-d,23),(53-d,17),(63-d,20),(70-d,30),(67-d,37),(37-d,37)],'N');
    if t>.35:
        for i,x in enumerate((40,52,64)):y=40+int((t*18+i*4)%10);line(c,[(x,y),(x-3,y+6)],'B',2)
    line(c,[(32,10),(36,6),(44,6),(48,10),(48,15),(41,20)],'P',3);c.rect(39,23,4,4,'P');c.outline();return c


def frame_must(f,n):
    c=Canvas();t=f/n
    # A safety rule requires everyone to wear a helmet before entering.
    c.rect(43,7,31,66,'N');c.rect(47,11,23,58,'D');c.rect(7,38,28,25,'S');c.rect(7,38,28,6,'H');c.rect(13,49,4,3,'K');c.rect(25,49,4,3,'K');c.rect(5,63,32,12,'B');d=round(14*(1-min(1,t*1.5)));poly(c,[(5,36-d),(8,26-d),(17,21-d),(26,21-d),(34,27-d),(38,36-d)],'Y');c.rect(4,35-d,35,5,'O');c.rect(50,17,17,17,'W');poly(c,[(52,28),(55,22),(62,22),(65,28)],'Y');c.rect(51,28,15,3,'O');c.rect(54,44,9,9,'G' if t>.65 else 'R');c.outline();return c


def frame_have_to(f,n):
    c=Canvas();t=f/n
    # A deadline means a pupil has to finish an assignment before leaving.
    c.rect(5,55,70,9,'T');c.rect(10,64,5,11,'H');c.rect(65,64,5,11,'H');c.rect(9,22,25,25,'E');c.rect(9,22,25,6,'h');c.rect(24,33,4,3,'K');c.rect(6,47,31,8,'P');c.rect(37,36,32,20,'W');c.rect(41,40,22,3,'N');c.rect(41,46,16,2,'N');d=round(3*sin(t*4*pi));line(c,[(32,49),(39,52),(48+d,47)],'E',5);line(c,[(50+d,39),(45+d,49)],'B',2);x=60;y=17;r=11;poly(c,[(x+round(r*cos(a*pi/16)),y+round(r*sin(a*pi/16))) for a in range(32)],'W');line(c,[(60,17),(60,9)],'D',2);a=t*pi/2;line(c,[(60,17),(60+round(8*cos(a)),17+round(8*sin(a)))],'R',2);c.outline();return c


def frame_should(f,n):
    c=Canvas();t=f/n
    # A person considers a beneficial health choice, presented as advice.
    c.rect(8,38,26,27,'S');c.rect(8,38,26,6,'A');c.rect(14,49,4,3,'K');c.rect(25,49,4,3,'K');c.rect(5,65,32,10,'G');c.rect(48,41,20,23,'W');c.rect(51,44,14,17,'C');c.rect(55,7,9,12,'Y');poly(c,[(46,23),(52,17),(67,17),(73,23),(70,33),(49,33)],'M');c.rect(57,19,3,9,'W');c.rect(54,22,9,3,'W');d=round(3*sin(t*2*pi));line(c,[(38,48),(43+d,52),(49+d,43)],'G',3);c.outline();return c


def frame_ought(f,n):
    c=Canvas();t=f/n
    # A person considers returning a lost wallet as the right thing to do.
    c.rect(8,14,24,24,'E');c.rect(8,14,24,6,'h');c.rect(23,24,4,3,'K');c.rect(5,38,30,35,'B');c.rect(50,14,24,24,'S');c.rect(50,14,24,6,'H');c.rect(54,24,4,3,'K');c.rect(47,38,28,35,'G');x=25+round(15*min(1,t*1.5));c.rect(x,45,20,14,'H');c.rect(x+3,48,14,4,'T');c.rect(x+15,53,3,3,'Y');line(c,[(30,56),(x+3,55)],'E',5);line(c,[(50,58),(46,53)],'S',5);line(c,[(32,9),(39,16),(50,5)],'G',3);c.outline();return c


def frame_shall(f,n):
    c=Canvas();t=f/n
    # Two companions discuss the proposal of going somewhere together.
    for x,skin,hair,shirt in ((8,'S','A','P'),(48,'E','h','B')):
        c.rect(x,39,24,24,skin);c.rect(x,39,24,6,hair);c.rect(x+5,49,4,3,'K');c.rect(x+15,49,4,3,'K');c.rect(x-2,63,28,12,shirt)
    poly(c,[(6,6),(72,6),(76,12),(76,28),(68,34),(28,34),(18,42),(18,34),(6,28)],'W');c.rect(13,14,13,16,'T');poly(c,[(10,14),(20,8),(29,14)],'R');line(c,[(32,23),(47,23)],'O',3);poly(c,[(43,18),(51,23),(43,28)],'O');d=round(2*sin(t*2*pi));line(c,[(57,14+d),(61,10+d),(67,14+d),(67,18+d),(62,23+d)],'P',2);c.rect(60,26+d,3,3,'P');c.outline();return c

ACTIONS_MODALITY={
 "can't":(frame_cannot,'A person cannot reach an object on a high shelf despite trying.'),
 'could':(frame_could,'A possible route across a gap offers an alternative action.'),
 'might':(frame_might,'Changing weather illustrates an uncertain possibility of rain.'),
 'must':(frame_must,'A mandatory helmet rule must be satisfied before entry.'),
 'have to':(frame_have_to,'A deadline obliges a pupil to finish an assignment.'),
 'should':(frame_should,'A beneficial health choice is presented as advice.'),
 'ought':(frame_ought,'Returning a lost wallet illustrates moral obligation.'),
 'shall':(frame_shall,'Two companions consider a shared outing, using the proposal sense.'),
}
