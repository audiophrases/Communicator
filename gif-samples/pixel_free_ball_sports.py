"""Individually choreographed ball-sport illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_basketball(f,n):
    c=Canvas();t=f/n
    c.rect(66,14,7,59,'N');c.rect(53,8,21,24,'W');c.rect(56,12,15,16,'C');c.rect(49,31,20,3,'R');line(c,[(50,34),(54,46),(64,46),(68,34)],'N',1);line(c,[(54,34),(60,46),(64,34)],'N',1);c.rect(5,73,70,3,'T')
    c.rect(14,32,12,13,'E');c.rect(14,32,12,4,'h');c.rect(12,45,17,15,'B');line(c,[(16,60),(11,70)],'D',5);line(c,[(25,60),(29,70)],'D',5);d=round(4*sin(t*2*pi));line(c,[(27,47),(32,34),(34,22-d)],'E',4);line(c,[(13,47),(8,40),(12,32)],'E',4)
    u=min(1,t*1.25);x=34+round(25*u);y=23+round(18*u-34*sin(pi*u));poly(c,[(x+round(6*cos(a*pi/12)),y+round(6*sin(a*pi/12))) for a in range(24)],'O');line(c,[(x-5,y),(x+5,y)],'H',1);line(c,[(x,y-5),(x,y+5)],'H',1);c.outline();return c


def frame_baseball(f,n):
    c=Canvas();t=f/n
    c.rect(5,71,70,4,'G');poly(c,[(28,69),(45,69),(51,73),(37,77),(24,73)],'W');c.rect(29,12,13,14,'S');c.rect(27,10,17,6,'R');c.rect(38,14,10,3,'R');c.rect(26,26,19,24,'W');c.rect(28,30,15,4,'B');line(c,[(30,50),(20,69)],'D',6);line(c,[(40,50),(48,69)],'D',6)
    a=-1.9+2.8*min(1,t*1.5);hx=39+round(11*cos(a));hy=34+round(10*sin(a));line(c,[(28,31),(34,40),(hx,hy)],'S',4);line(c,[(42,30),(48,36),(hx,hy)],'S',4);tx=hx+round(23*cos(a));ty=hy+round(23*sin(a));line(c,[(hx,hy),(tx,ty)],'T',5);line(c,[(hx,hy),(hx+round(5*cos(a)),hy+round(5*sin(a)))],'H',3)
    u=min(1,t*1.3);x=69-round(20*u) if u<.55 else 58+round(12*(u-.55)/.45);y=37 if u<.55 else 37-round(24*(u-.55)/.45);c.rect(x-3,y-3,7,7,'W');line(c,[(x-1,y-2),(x+1,y+2)],'R',1);c.outline();return c


def frame_hockey(f,n):
    c=Canvas();t=f/n
    c.rect(5,8,70,65,'C');c.rect(5,58,70,14,'W');c.rect(54,24,19,29,'W');line(c,[(54,53),(54,24),(73,24),(73,53)],'R',3)
    for x in range(58,73,5):line(c,[(x,28),(x,51)],'N',1)
    c.rect(15,13,14,12,'B');c.rect(17,21,12,7,'S');c.rect(11,28,21,19,'R');line(c,[(17,47),(9,61),(19,64)],'B',6);line(c,[(27,47),(38,60),(47,61)],'B',6);c.rect(8,65,16,3,'D');c.rect(35,64,15,3,'D');d=round(5*sin(t*pi));line(c,[(30,31),(38,41),(43+d,45)],'S',4);line(c,[(31,32),(48+d,57),(57+d,57)],'H',3);x=49+round(13*min(1,t*1.35));c.rect(x-3,54,7,4,'K');c.outline();return c


def frame_rugby(f,n):
    c=Canvas();t=f/n
    c.rect(5,9,70,65,'G');c.rect(5,64,70,2,'W');line(c,[(59,49),(59,12),(59,30),(72,30),(72,12),(72,49)],'W',3)
    x=20+round(19*t);d=round(4*sin(t*6*pi));c.rect(x-6,19,13,13,'E');c.rect(x-6,19,13,4,'H');c.rect(x-9,32,19,20,'B');c.rect(x-9,39,19,4,'W');line(c,[(x-5,52),(x-10-d,62),(x-12+d,71)],'D',5);line(c,[(x+5,52),(x+12+d,59),(x+6-d,71)],'D',5);poly(c,[(x+3,33),(x+10,29),(x+20,36),(x+18,44),(x+10,46),(x+2,40)],'T');line(c,[(x+9,34),(x+15,41)],'W',2);line(c,[(x-7,35),(x-1,45),(x+9,43)],'E',4);c.outline();return c


def frame_golf(f,n):
    c=Canvas();t=f/n
    c.rect(5,64,70,10,'G');c.rect(62,23,2,43,'D');poly(c,[(64,23),(74,28),(64,34)],'R');c.rect(58,66,10,3,'D');c.rect(17,13,13,14,'S');c.rect(15,11,17,5,'B');c.rect(25,14,10,3,'B');c.rect(14,27,19,24,'G');line(c,[(19,51),(14,64)],'T',5);line(c,[(28,51),(33,64)],'T',5);a=-1.8+3.1*min(1,t*1.6);hx=30+round(7*cos(a));hy=35+round(7*sin(a));line(c,[(18,31),(24,40),(hx,hy)],'S',4);line(c,[(30,30),(36,37),(hx,hy)],'S',4);tx=hx+round(22*cos(a));ty=hy+round(22*sin(a));line(c,[(hx,hy),(tx,ty)],'N',2);c.rect(tx-3,ty,7,4,'D');u=min(1,max(0,(t-.3)*1.7));x=39+round(23*u);y=61-round(18*sin(u*pi));c.rect(x-2,y-2,5,5,'W');c.outline();return c


def frame_goal(f,n):
    c=Canvas();t=f/n
    # A football crosses the line and enters the goal net.
    c.rect(5,62,70,12,'G');c.rect(38,14,35,48,'N');c.rect(40,16,31,44,'W')
    for x in range(43,72,7):line(c,[(x,17),(x,60)],'N',1)
    for y in range(22,61,7):line(c,[(40,y),(71,y)],'N',1)
    line(c,[(38,62),(38,14),(73,14),(73,62)],'W',4);u=min(1,t*1.35);x=13+round(43*u);y=60-round(22*sin(u*pi*.7));poly(c,[(x+round(7*cos(a*pi/16)),y+round(7*sin(a*pi/16))) for a in range(32)],'W');poly(c,[(x-3,y-2),(x+1,y-4),(x+4,y),(x+1,y+4),(x-3,y+2)],'D');
    if u>.8:line(c,[(47,7),(52,3),(57,7)],'Y',2);c.rect(61,5,5,3,'Y')
    c.outline();return c


def frame_net(f,n):
    c=Canvas();t=f/n
    # A ball strikes a sports net, visibly flexing its mesh.
    c.rect(7,11,4,61,'H');c.rect(69,11,4,61,'H');d=round(8*sin(pi*t))
    for i in range(9):
        x=11+i*7;line(c,[(x,16),(x,34),(x+round(d*sin(i*pi/8)),49),(x,65)],'N',2)
    for i in range(8):
        y=16+i*7;line(c,[(11,y),(29,y),(40,y+round(d*sin(i*pi/7))),(51,y),(69,y)],'N',2)
    x=40;y=43+round(6*sin(pi*t));poly(c,[(x+round(9*cos(a*pi/16)),y+round(9*sin(a*pi/16))) for a in range(32)],'Y');line(c,[(x-7,y),(x+7,y)],'O',2);c.outline();return c

NUMBERS_BALL_SPORTS={
 'basketball':(frame_basketball,'A basketball player shoots an orange ball toward a raised hoop.'),
 'baseball':(frame_baseball,'A capped baseball player swings a wooden bat toward a stitched ball.'),
 'hockey':(frame_hockey,'A player on ice pushes a puck toward a hockey goal.'),
 'rugby':(frame_rugby,'A rugby player runs carrying an oval ball toward H-shaped posts.'),
 'golf':(frame_golf,'A golfer swings a club toward a ball that travels toward the flag.'),
 'goal':(frame_goal,'A football enters a goal net across the goal line.'),
 'net':(frame_net,'A sports ball presses into a flexible woven net.'),
}
