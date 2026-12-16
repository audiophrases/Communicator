"""Individual scientific and natural-world concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_chemical(f,n):
    c=Canvas();t=f/n
    # A laboratory reagent bottle beside a flask containing a visibly reacting liquid.
    c.rect(9,24,25,48,'N');c.rect(14,15,15,12,'D');c.rect(13,13,17,6,'B');c.rect(12,38,19,21,'W');poly(c,[(21,40),(29,48),(21,56),(13,48)],'O');c.rect(20,43,3,7,'K');c.rect(20,52,3,2,'K');poly(c,[(49,9),(62,9),(62,33),(73,58),(72,69),(65,73),(44,73),(37,68),(37,58),(49,33)],'W');poly(c,[(41,52),(51,50),(62,53),(69,52),(72,64),(66,69),(45,69),(40,64)],'P');line(c,[(49,9),(49,33),(37,58),(37,68),(44,73),(65,73),(72,69),(73,58),(62,33),(62,9)],'N',2);c.rect(47,7,17,5,'N')
    for i in range(5):
        y=63-int((t*18+i*6)%15);x=45+i*5;c.rect(x,y,3,3,'M')
    c.outline();return c


def frame_energy(f,n):
    c=Canvas();t=f/n
    # Stored electrical energy travels from a battery through a circuit to light a bulb.
    c.rect(8,27,19,36,'B');c.rect(13,22,9,6,'N');c.rect(13,36,9,18,'G');c.rect(16,30,3,9,'W');c.rect(13,33,9,3,'W');c.rect(13,57,9,3,'W');line(c,[(17,22),(17,13),(58,13),(58,27)],'H',3);line(c,[(17,63),(17,70),(58,70),(58,55)],'H',3);poly(c,[(46,33),(50,26),(65,26),(72,34),(72,43),(65,51),(65,56),(51,56),(51,51),(45,43)],'Y');c.rect(51,55,14,9,'N');line(c,[(53,48),(58,38),(63,48)],'O',2);d=round(3*sin(t*2*pi));line(c,[(39,30),(36-d,26)],'O',3);line(c,[(74,27),(77,24+d)],'O',2)
    x=20+int(t*35);c.rect(x,11,5,5,'Y');c.outline();return c


def frame_nuclear(f,n):
    c=Canvas();t=f/n
    # A stylized nuclear power station with cooling towers and an atomic-nucleus emblem.
    c.rect(5,61,70,13,'G');c.rect(9,44,61,20,'N');c.rect(14,49,10,9,'B');c.rect(30,49,10,9,'B');poly(c,[(45,61),(49,38),(46,23),(59,23),(56,38),(61,61)],'N');poly(c,[(60,61),(64,40),(61,28),(73,28),(70,40),(75,61)],'W');c.rect(47,22,12,4,'D');c.rect(61,27,12,4,'D')
    for i in range(3):
        u=(t+i/3)%1;x=54+round(7*u);y=19-round(12*u);r=3+round(3*u);poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'N')
    for x,y,col in ((20,18,'R'),(28,18,'B'),(24,11,'B'),(24,25,'R')):poly(c,[(x+round(5*cos(a*pi/12)),y+round(5*sin(a*pi/12))) for a in range(24)],col)
    c.outline();return c


def frame_renewable(f,n):
    c=Canvas();t=f/n
    # Wind and sunlight continuously supply electricity through two renewable sources.
    c.rect(5,5,70,69,'C');c.rect(5,60,70,14,'G');c.rect(12,10,13,13,'Y');c.rect(47,24,5,42,'W');a=t*2*pi
    for i in range(3):
        ang=a+i*2*pi/3;dx=cos(ang);dy=sin(ang);px=-dy;py=dx;poly(c,[(50,26),(50+round(8*dx+4*px),26+round(8*dy+4*py)),(50+round(21*dx),26+round(21*dy)),(50+round(8*dx-2*px),26+round(8*dy-2*py))],'W')
    c.rect(47,23,6,6,'N');poly(c,[(10,43),(35,43),(43,59),(5,59)],'B');line(c,[(9,51),(39,51)],'C',2);line(c,[(18,43),(15,59)],'C',2);line(c,[(27,43),(30,59)],'C',2);c.rect(21,59,5,8,'D');c.outline();return c


def frame_living(f,n):
    c=Canvas();t=f/n
    # A living seedling grows while a small bird visibly opens and closes its beak.
    c.rect(5,5,33,69,'L');c.rect(42,5,33,69,'C');c.rect(5,59,33,15,'T');u=min(1,t*1.3);h=14+round(19*u);line(c,[(22,59),(22,59-h)],'g',3);poly(c,[(22,49),(11,40),(7,41),(10,50),(17,53),(22,51)],'G');poly(c,[(22,59-h),(29,50-h),(36,51-h),(33,59-h),(27,63-h)],'G');poly(c,[(46,44),(51,32),(62,33),(70,43),(66,54),(53,56),(45,50)],'B');poly(c,[(58,32),(64,22),(71,25),(74,34),(68,41),(59,38)],'B');c.rect(68,29,3,3,'K');d=round(3*abs(sin(t*4*pi)));poly(c,[(73,32),(77,35),(73,36+d)],'Y');poly(c,[(49,40),(59,38),(63,45),(55,50)],'b');line(c,[(54,54),(54,62)],'O',2);line(c,[(62,54),(62,62)],'O',2);line(c,[(43,63),(74,63)],'H',4);c.outline();return c


def frame_natural(f,n):
    c=Canvas();t=f/n
    # A freshly picked apple still attached to its leafy branch illustrates a naturally occurring product.
    line(c,[(8,13),(36,17),(72,6)],'H',7);line(c,[(39,17),(41,28)],'H',4);d=round(3*sin(t*2*pi));poly(c,[(40,17),(49,6+d),(65,9+d),(59,20+d),(48,23+d)],'G');line(c,[(43,18),(59,12+d)],'g',2);poly(c,[(39,32),(27,25),(15,31),(10,44),(15,59),(25,70),(37,67),(47,71),(61,62),(68,45),(61,32),(49,25)],'R');poly(c,[(16,40),(22,33),(29,34),(26,40),(22,49),(17,48)],'O');poly(c,[(49,27),(61,32),(68,45),(61,62),(47,71),(42,64),(53,57),(57,43)],'r');c.outline();return c


def frame_nature(f,n):
    c=Canvas();t=f/n
    # A complete natural scene combines mountains, forest, water and a flying bird.
    c.rect(5,5,70,69,'C');poly(c,[(5,47),(23,11),(41,47)],'N');poly(c,[(32,47),(54,15),(75,47)],'D');poly(c,[(15,27),(23,11),(32,30),(24,26),(20,30)],'W');poly(c,[(45,29),(54,15),(64,30),(55,27),(50,30)],'W');c.rect(5,46,70,28,'G');poly(c,[(36,46),(44,46),(39,55),(45,61),(58,74),(21,74),(34,62),(30,54)],'B')
    for x,y in ((12,38),(22,46),(66,39)):
        c.rect(x-2,y+15,4,15,'H');poly(c,[(x,y),(x-8,y+18),(x+8,y+18)],'g');poly(c,[(x,y+8),(x-10,y+24),(x+10,y+24)],'G')
    x=37+round(8*sin(t*pi));d=round(3*sin(t*6*pi));line(c,[(x-7,10+d),(x,14),(x+7,10+d)],'D',2);c.rect(35,67,13,2,'C');c.outline();return c


def frame_substance(f,n):
    c=Canvas();t=f/n
    # Three specimens present distinct substances: crystalline solid, liquid and granular material.
    for x in (7,31,55):
        c.rect(x,16,19,51,'W');c.rect(x,12,19,5,'N');line(c,[(x,17),(x,67),(x+19,67),(x+19,17)],'N',2)
    poly(c,[(10,52),(16,37),(23,43),(23,62),(11,62)],'P');poly(c,[(10,52),(16,37),(17,53)],'M');d=round(2*sin(t*2*pi));poly(c,[(34,43+d),(42,42-d),(47,43+d),(47,63),(34,63)],'B');poly(c,[(58,57),(65,48),(71,55),(71,63),(58,63)],'Y')
    for x,y in ((60,57),(64,55),(68,59),(64,61)):c.rect(x,y,2,2,'y')
    c.outline();return c

NATURE_SCIENCE={
 'chemical':(frame_chemical,'A laboratory reagent bottle stands beside a flask of bubbling liquid.'),
 'energy':(frame_energy,'Stored electrical energy from a battery travels through a circuit and lights a bulb.'),
 'nuclear':(frame_nuclear,'A stylized nuclear power station appears beside a simplified atomic nucleus.'),
 'renewable':(frame_renewable,'A rotating wind turbine and solar panel illustrate renewable energy sources.'),
 'living':(frame_living,'A growing seedling and a bird illustrate living organisms from different biological groups.'),
 'natural':(frame_natural,'An apple growing on its leafy branch illustrates the naturally occurring sense.'),
 'nature':(frame_nature,'Mountains, forest, a river and a flying bird form a natural landscape.'),
 'substance':(frame_substance,'Three sample vessels contain crystalline, liquid and granular substances.'),
}
