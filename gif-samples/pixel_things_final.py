"""Final individually authored things-page concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_environment(f,n):
    c=Canvas();t=f/n
    # A complete natural setting combines land, water, vegetation and wildlife.
    c.rect(5,5,70,69,'C');c.rect(59,12,10,10,'Y');poly(c,[(5,40),(22,18),(43,40)],'N');poly(c,[(29,40),(49,13),(75,40)],'D');poly(c,[(42,23),(49,13),(57,23),(49,20)],'W');c.rect(5,40,70,34,'G');poly(c,[(46,40),(54,40),(49,48),(60,56),(57,62),(40,74),(19,74),(38,61),(43,55),(36,48)],'B')
    for i,(x,y) in enumerate(((13,35),(24,44),(68,43))):
        c.rect(x-2,y+15,5,12,'H');poly(c,[(x,y),(x-10,y+19),(x+10,y+19)],'g')
    d=round(3*sin(t*2*pi));line(c,[(10+d,13),(15+d,16),(20+d,13)],'D',2);line(c,[(39,64),(48,64)],'C',2);c.outline();return c


def frame_recycle(f,n):
    c=Canvas();t=f/n
    # Three individual recycling arrows surround a used plastic bottle.
    for i in range(3):
        a=-pi/2+i*2*pi/3;pts=[(40+round(28*cos(a+j*pi/24)),40+round(28*sin(a+j*pi/24))) for j in range(13)];cl='G' if (i-int(t*3))%3 else 'g';line(c,pts,cl,7);x,y=pts[-1];b=a+pi/2;vx=cos(b+pi/2);vy=sin(b+pi/2);ux=cos(b);uy=sin(b);poly(c,[(x+round(8*vx),y+round(8*vy)),(x-round(8*vx)+round(6*ux),y-round(8*vy)+round(6*uy)),(x-round(8*vx)-round(6*ux),y-round(8*vy)-round(6*uy))],cl)
    c.rect(36,23,8,6,'B');poly(c,[(36,29),(44,29),(44,35),(49,40),(49,56),(31,56),(31,40),(36,35)],'C');c.rect(31,43,18,8,'W');c.rect(35,45,10,3,'G');c.outline();return c


def frame_life(f,n):
    c=Canvas();t=f/n
    # A life cycle progresses from infancy to adulthood and later life.
    for i,(x,y,h,skin,hair,shirt) in enumerate(((12,49,20,'S','H','Y'),(30,34,35,'E','h','G'),(48,17,52,'S','A','B'),(67,21,48,'S','N','P'))):
        c.rect(x-6,y,12,12,skin);c.rect(x-6,y,12,3,hair);c.rect(x-3,y+5,2,2,'K');c.rect(x+2,y+5,2,2,'K');c.rect(x-7,y+12,14,max(6,h-21),shirt);c.rect(x-6,65,5,9,'D');c.rect(x+1,65,5,9,'D')
    x=8+round(60*t);c.rect(x-3,6,6,5,'O');line(c,[(8,11),(72,11)],'N',1);c.outline();return c


def frame_reason(f,n):
    c=Canvas();t=f/n
    # Rain explains the choice to carry an umbrella: cause followed by consequence.
    c.rect(5,7,33,62,'C');c.rect(42,7,33,62,'L');poly(c,[(8,24),(8,18),(15,14),(20,16),(25,10),(32,16),(35,24)],'N')
    for i,x in enumerate((12,22,32)):
        y=29+int((t*18+i*5)%27);line(c,[(x,y),(x-3,y+5)],'B',2)
    poly(c,[(43,33),(47,24),(54,18),(63,18),(70,24),(74,33)],'R');line(c,[(58,33),(58,48),(62,51),(65,47)],'H',2);c.rect(51,46,12,11,'S');c.rect(51,46,12,3,'H');c.rect(49,57,16,11,'G');d=round(2*sin(t*2*pi));poly(c,[(30+d,36),(43+d,36),(43+d,31),(50+d,40),(43+d,49),(43+d,44),(30+d,44)],'O');c.outline();return c


def frame_way(f,n):
    c=Canvas();t=f/n
    # A particular way through a landscape is traced from a starting point to a destination.
    c.rect(5,5,70,70,'G');line(c,[(15,70),(15,48),(38,48),(38,25),(64,25),(64,9)],'T',12);line(c,[(15,70),(15,48),(38,48),(38,25),(64,25),(64,9)],'L',3)
    for x,y in ((10,12),(55,42),(57,59)):c.rect(x-2,y+9,5,9,'H');poly(c,[(x,y),(x-7,y+12),(x+7,y+12)],'g')
    pts=[(15,70),(15,48),(38,48),(38,25),(64,25),(64,9)];u=min(4,int(t*5));v=t*5-u;a,b=pts[u],pts[u+1];x=round(a[0]+(b[0]-a[0])*v);y=round(a[1]+(b[1]-a[1])*v);c.rect(x-4,y-4,9,9,'B');c.rect(x-2,y-2,5,5,'C');c.rect(61,5,7,8,'R');c.outline();return c


def frame_stuff(f,n):
    c=Canvas();t=f/n
    # A loosely arranged assortment of unrelated everyday possessions.
    c.rect(6,43,68,31,'T');c.rect(9,46,62,25,'L');c.rect(11,54,57,17,'H');c.rect(14,22,23,33,'B');c.rect(17,26,17,22,'C');c.rect(25,49,5,3,'W');poly(c,[(38,25),(53,25),(56,51),(35,51)],'R');line(c,[(56,32),(63,32),(63,44),(56,44)],'R',3);c.rect(39,20,13,5,'D');c.rect(58,38,12,22,'P');c.rect(60,41,8,4,'M');poly(c,[(10,58),(29,53),(41,62),(22,69)],'G');c.rect(20,59,12,3,'W');d=round(3*sin(t*2*pi));line(c,[(38,58),(58+d,69)],'Y',4);poly(c,[(37,56),(33,56),(36,62)],'H');c.outline();return c

THINGS_FINAL={
 'environment':(frame_environment,'An integrated natural environment contains mountains, vegetation, water and wildlife.'),
 'recycle':(frame_recycle,'Three circulating recycling arrows surround a used plastic bottle.'),
 'life':(frame_life,'Successive stages of human life progress from infancy to later adulthood.'),
 'reason':(frame_reason,'Rain is presented as the reason for using an umbrella.'),
 'way':(frame_way,'A moving marker traces a particular route through a landscape, using the cami sense.'),
 'stuff':(frame_stuff,'An informal assortment of unrelated everyday possessions is gathered together.'),
}
