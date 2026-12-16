"""Individually drawn drinks and drinking vessels. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_water(f,n):
    c=Canvas();t=f/n
    # A transparent glass fills with clear water from a tap.
    c.rect(8,10,29,12,'N');c.rect(8,13,29,4,'W');c.rect(33,10,17,12,'N');c.rect(43,16,12,16,'N');c.rect(41,29,16,6,'D');c.rect(20,5,7,9,'D');c.rect(12,5,23,4,'C')
    for i in range(4):y=36+int((t*18+i*5)%20);c.rect(47,y,5,6,'C')
    poly(c,[(28,40),(72,40),(65,74),(35,74)],'N');poly(c,[(32,44),(68,44),(62,70),(38,70)],'W')
    h=8+round(15*min(1,t*1.6));poly(c,[(36,70-h),(64,70-h),(62,70),(38,70)],'C');line(c,[(36,70-h),(50,68-h),(64,70-h)],'B',2);c.rect(38,48,3,17,'L');c.outline();return c


def frame_juice(f,n):
    c=Canvas();t=f/n
    # Orange juice is paired with an orange and its segmented cut surface.
    poly(c,[(30,12),(69,12),(65,72),(35,72)],'N');poly(c,[(34,16),(65,16),(61,68),(39,68)],'W');poly(c,[(36,30),(64,30),(61,68),(39,68)],'O');c.rect(40,34,4,27,'Y');c.rect(35,29,30,3,'Y')
    line(c,[(54,49),(61,8),(72,4)],'R',4);line(c,[(59,16),(61,8),(72,4)],'M',1)
    x,y=21,56
    for r,col in ((18,'o'),(15,'Y'),(12,'O')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    for i in range(8):a=i*pi/4;line(c,[(x,y),(x+round(11*cos(a)),y+round(11*sin(a)))],'L',2)
    for i in range(3):c.rect(48+i*4,50-int((t*19+i*7)%23),2,3,'Y')
    c.outline();return c


def frame_coffee(f,n):
    c=Canvas();t=f/n
    # Dark coffee in a small ceramic espresso cup, with coffee beans beside it.
    poly(c,[(8,62),(19,55),(57,55),(70,62),(64,70),(18,70)],'N');poly(c,[(13,62),(22,59),(58,59),(65,63),(58,67),(22,67)],'W')
    line(c,[(53,33),(66,33),(72,40),(68,50),(56,53)],'W',8);line(c,[(57,37),(65,37),(67,42),(63,47),(56,47)],'N',2)
    poly(c,[(10,30),(57,30),(55,51),(47,61),(22,61),(14,51)],'W');poly(c,[(10,30),(20,23),(47,23),(57,30),(47,37),(20,37)],'N');poly(c,[(15,30),(23,26),(44,26),(52,30),(44,34),(23,34)],'H');line(c,[(24,29),(34,27),(44,29)],'T',2)
    for x,y in ((8,72),(22,75),(36,72)):
        poly(c,[(x-5,y-3),(x+2,y-6),(x+6,y-2),(x+3,y+3),(x-4,y+3)],'H');line(c,[(x-3,y+1),(x+2,y-3)],'T',1)
    for i,x in enumerate((25,39)):
        d=round(4*sin(t*2*pi+i));line(c,[(x,21),(x-3,15+d),(x+3,9+d),(x,4)],'N',2)
    c.outline();return c


def frame_tea(f,n):
    c=Canvas();t=f/n
    # A transparent cup of amber tea, tea bag and recognizable tag.
    poly(c,[(10,64),(21,59),(57,59),(68,64),(58,71),(21,71)],'N');c.rect(24,62,31,5,'W')
    line(c,[(57,29),(68,29),(73,37),(69,47),(57,49)],'N',7)
    poly(c,[(10,26),(59,26),(55,55),(47,64),(22,64),(14,55)],'C');poly(c,[(14,30),(55,30),(51,53),(45,60),(24,60),(18,53)],'T');c.rect(18,34,34,4,'Y');c.rect(20,39,4,14,'L')
    d=round(3*sin(t*2*pi));c.rect(31,40+d,13,15,'H');c.rect(33,42+d,9,10,'T');line(c,[(37,40+d),(37,19),(58,19),(58,44)],'W',2);c.rect(54,44,12,15,'G');c.rect(57,47,6,3,'W')
    for i,x in enumerate((22,44)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,23),(x-3,17+d),(x+2,10+d),(x,5)],'N',2)
    c.outline();return c


def frame_bottle(f,n):
    c=Canvas();t=f/n
    # A capped reusable water bottle, with a narrow neck and molded body.
    c.rect(28,5,24,10,'B');c.rect(31,6,4,8,'b');c.rect(39,6,4,8,'b');c.rect(47,6,3,8,'b')
    poly(c,[(30,15),(50,15),(50,24),(59,34),(59,65),(54,74),(26,74),(21,65),(21,34),(30,24)],'C');poly(c,[(25,41),(55,41),(55,64),(51,70),(29,70),(25,64)],'B');c.rect(27,30,4,32,'W');c.rect(51,35,3,26,'N')
    c.rect(21,43,38,19,'W');poly(c,[(40,45),(34,52),(34,56),(40,60),(46,56),(46,52)],'B')
    d=round(3*sin(t*2*pi));line(c,[(26,40),(40,39+d),(54,40)],'C',2);c.outline();return c


def frame_glass(f,n):
    c=Canvas();t=f/n
    # A clear empty drinking glass, with rim, transparency and thick base.
    poly(c,[(15,14),(65,14),(58,68),(52,75),(28,75),(22,68)],'N');poly(c,[(19,18),(61,18),(54,66),(49,70),(31,70),(26,66)],'C');poly(c,[(23,23),(57,23),(51,64),(29,64)],'W')
    poly(c,[(15,14),(25,7),(55,7),(65,14),(55,22),(25,22)],'N');poly(c,[(20,14),(28,11),(52,11),(60,14),(52,18),(28,18)],'W')
    d=round(4*sin(t*2*pi));line(c,[(28,27+d),(32,50+d)],'C',4);line(c,[(55,27),(52,43)],'N',2);c.rect(30,67,20,3,'C');c.outline();return c


def frame_cup(f,n):
    c=Canvas();t=f/n
    # An empty ceramic mug is viewed from a slightly elevated angle, revealing its handle and hollow rim.
    line(c,[(57,30),(68,30),(74,38),(74,48),(67,56),(57,56)],'b',10);line(c,[(60,33),(67,33),(70,39),(70,47),(65,51),(59,51)],'C',3)
    poly(c,[(8,23),(58,23),(58,62),(52,73),(15,73),(8,62)],'B');poly(c,[(8,23),(19,15),(47,15),(58,23),(47,32),(19,32)],'C');poly(c,[(13,23),(21,19),(45,19),(53,23),(45,27),(21,27)],'D');c.rect(15,35,6,25,'C');c.rect(48,34,7,30,'b')
    d=round(2*sin(t*2*pi));line(c,[(18,36+d),(18,46+d)],'W',2);c.rect(18,69,32,4,'b');c.outline();return c


def frame_bowl(f,n):
    c=Canvas();t=f/n
    # An empty deep bowl has an open oval rim, curved sides and a small foot.
    poly(c,[(5,30),(16,19),(30,14),(50,14),(64,19),(75,30),(70,48),(60,62),(48,69),(32,69),(20,62),(10,48)],'P')
    poly(c,[(5,30),(16,19),(30,14),(50,14),(64,19),(75,30),(64,41),(50,45),(30,45),(16,41)],'M');poly(c,[(10,30),(20,23),(31,19),(49,19),(60,23),(70,30),(60,36),(49,40),(31,40),(20,36)],'p');poly(c,[(16,31),(28,30),(52,30),(64,31),(55,37),(25,37)],'P')
    poly(c,[(11,43),(26,50),(54,50),(69,43),(60,62),(48,69),(32,69),(20,62)],'p');c.rect(28,68,24,5,'P')
    d=round(3*sin(t*2*pi));line(c,[(17+d,44),(23+d,48)],'M',3);c.outline();return c

FOOD_DRINKS={
 'water':(frame_water,'Clear water flows from a tap into a glass.'),
 'juice':(frame_juice,'A glass of orange juice with a straw and segmented orange half.'),
 'coffee':(frame_coffee,'Dark steaming coffee in an espresso cup, with coffee beans beside it.'),
 'tea':(frame_tea,'Amber tea in a transparent cup with a tea bag and tag.'),
 'bottle':(frame_bottle,'A capped reusable water bottle has a narrow neck and molded body.'),
 'glass':(frame_glass,'A transparent empty drinking glass has a visible rim and thick base.'),
 'cup':(frame_cup,'An empty ceramic mug has a distinctive side handle and open rim.'),
 'bowl':(frame_bowl,'An empty deep bowl has a wide oval rim, curved sides and small foot.'),
}
