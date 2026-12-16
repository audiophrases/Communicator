"""Individual natural materials and physical states. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_coal(f,n):
    c=Canvas();t=f/n
    # Irregular black coal fragments with sharp fractures and subdued mineral reflections.
    poly(c,[(6,54),(13,42),(26,35),(38,45),(35,62),(20,71),(8,66)],'D');poly(c,[(13,42),(26,35),(31,48),(20,54),(6,54)],'n');poly(c,[(20,54),(31,48),(35,62),(20,71)],'K');poly(c,[(30,39),(33,19),(48,10),(63,17),(72,34),(64,52),(45,57)],'D');poly(c,[(33,19),(48,10),(54,25),(43,38),(30,39)],'n');poly(c,[(54,25),(63,17),(72,34),(64,52),(43,38)],'K');poly(c,[(39,59),(48,49),(64,50),(74,62),(66,73),(45,73)],'D');line(c,[(48,49),(54,60),(45,73)],'K',2);d=round(4*sin(t*2*pi));line(c,[(37+d,24),(42+d,20),(46+d,20)],'N',2);c.outline();return c


def frame_dirt(f,n):
    c=Canvas();t=f/n
    # Earthy dirt clings to a formerly clean white shoe; falling crumbs reinforce the meaning.
    poly(c,[(12,18),(38,18),(40,35),(55,40),(70,43),(75,54),(71,65),(14,65),(7,55)],'W');poly(c,[(13,20),(38,20),(37,31),(15,31)],'N');c.rect(12,59,58,8,'D');
    for x,y in ((16,49),(23,52),(32,44),(39,52),(51,48),(61,56)):
        poly(c,[(x-5,y),(x-2,y-6),(x+5,y-3),(x+7,y+3),(x,y+5)],'T');c.rect(x,y,3,3,'H')
    for i,x in enumerate((21,35,53)):y=65+int((t*12+i*3)%8);c.rect(x,y,3,2,'H')
    c.outline();return c


def frame_dust(f,n):
    c=Canvas();t=f/n
    # A cloth sweeps a dusty shelf and dislodges a cloud of fine particles.
    c.rect(6,61,68,12,'H');c.rect(6,57,68,5,'T');x=10+round(37*t);poly(c,[(x,48),(x+9,43),(x+24,48),(x+26,56),(x,56)],'C');poly(c,[(x+5,48),(x+9,34),(x+17,30),(x+22,35),(x+21,47)],'S');
    for i in range(17):
        u=(t+i*.13)%1;xx=round(10+i*3.1+3*sin(u*pi));yy=round(54-30*u);c.rect(xx,yy,2+(i%3==0),2,'N')
    c.outline();return c


def frame_powder(f,n):
    c=Canvas();t=f/n
    # Fine white powder falls from an angled scoop into a shallow dark dish.
    poly(c,[(8,9),(31,12),(37,23),(33,33),(15,28),(7,19)],'N');poly(c,[(11,13),(29,15),(33,21),(29,25),(13,22)],'W');line(c,[(7,11),(4,7)],'D',5);poly(c,[(9,55),(71,55),(67,65),(55,73),(25,73),(13,65)],'P');poly(c,[(13,56),(25,51),(35,40),(43,39),(53,49),(67,56),(55,61),(25,61)],'W');
    for i in range(11):
        y=25+int((t*26+i*4)%19);x=30+(i*3)%9;c.rect(x,y,2,2,'N' if i%3==0 else 'W')
    for x,y in ((27,54),(43,49),(51,56),(35,56)):c.rect(x,y,2,1,'N')
    c.outline();return c


def frame_solid(f,n):
    c=Canvas();t=f/n
    # A solid block keeps its shape when moved between differently shaped containers.
    poly(c,[(6,41),(32,41),(32,72),(6,72)],'W');line(c,[(6,41),(6,72),(32,72),(32,41)],'N',3);poly(c,[(47,41),(74,41),(68,72),(53,72)],'W');line(c,[(47,41),(53,72),(68,72),(74,41)],'N',3);u=min(1,max(0,(t-.15)*1.5));x=10+round(41*u);y=44-round(34*sin(u*pi));poly(c,[(x,y+5),(x+9,y),(x+20,y+5),(x+20,y+21),(x+10,y+26),(x,y+21)],'B');poly(c,[(x,y+5),(x+9,y),(x+20,y+5),(x+10,y+10)],'C');poly(c,[(x+10,y+10),(x+20,y+5),(x+20,y+21),(x+10,y+26)],'b');c.outline();return c


def frame_gas(f,n):
    c=Canvas();t=f/n
    # Gas spreads throughout a sealed transparent chamber; moving dots symbolize its particles.
    c.rect(7,8,66,64,'W');c.rect(7,8,66,4,'N');c.rect(7,68,66,4,'N');c.rect(7,12,4,56,'N');c.rect(69,12,4,56,'N');c.rect(14,15,4,49,'C');
    for i in range(18):
        x=15+int((i*17+t*(9+i%4*6))%50);y=16+int((i*23+t*(15+i%3*8))%47);c.rect(x,y,3,3,'B');c.rect(x,y,1,1,'C')
    c.outline();return c


def frame_wooden(f,n):
    c=Canvas();t=f/n
    # A wooden plank displays grain, knots and end-grain rings on its cut face.
    poly(c,[(8,28),(54,9),(72,19),(72,48),(25,69),(8,57)],'T');poly(c,[(8,28),(54,9),(72,19),(25,39)],'L');poly(c,[(25,39),(72,19),(72,48),(25,69)],'H');
    for j in range(4):line(c,[(11,35+j*6),(18,38+j*6),(22,42+j*6)],'H',1)
    for j in range(4):line(c,[(29,43+j*6),(46,36+j*6),(57,29+j*6),(68,25+j*6)],'T',2)
    line(c,[(20,30),(34,22),(49,20),(58,17)],'T',2);line(c,[(28,32),(41,25),(47,26),(44,30),(36,32),(32,29)],'H',1);d=round(8*sin(t*pi));line(c,[(34+d,42),(39+d,40),(43+d,38)],'L',2);c.outline();return c


def frame_hole(f,n):
    c=Canvas();t=f/n
    # A dark opening in a solid surface is shown by a small ball falling through it.
    poly(c,[(6,35),(59,24),(74,40),(21,54)],'T');poly(c,[(6,35),(21,54),(21,70),(6,52)],'H');poly(c,[(21,54),(74,40),(74,56),(21,70)],'T');poly(c,[(23,38),(34,31),(49,32),(58,40),(49,47),(34,47)],'K');line(c,[(24,39),(34,32),(49,33),(57,40)],'H',3);u=min(1,t*1.35);y=9+round(32*u)
    if u<.95:
        r=7 if y<35 else max(1,7-round((y-35)*1.2));poly(c,[(40+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'R');c.rect(38,y-3,3,3,'O')
    c.outline();return c

NATURE_MATERIALS={
 'coal':(frame_coal,'Irregular black coal fragments with sharp fractures and subdued mineral reflections.'),
 'dirt':(frame_dirt,'Brown dirt clings to a white shoe and drops away in small crumbs.'),
 'dust':(frame_dust,'A cloth sweeps fine dust particles off a shelf into the air.'),
 'powder':(frame_powder,'Fine white powder falls from a scoop and collects in a shallow dish.'),
 'solid':(frame_solid,'A solid block moves between containers without changing its shape.'),
 'gas':(frame_gas,'A simplified particle model shows gas particles moving throughout a sealed chamber.'),
 'wooden':(frame_wooden,'A wooden plank displays characteristic grain, knots and end-grain lines.'),
 'hole':(frame_hole,'A dark opening passes through a solid surface and allows a small ball to fall inside.'),
}
