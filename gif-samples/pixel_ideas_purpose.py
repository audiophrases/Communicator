"""Individually authored action, purpose and influence concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_action(f,n):
    c=Canvas();t=f/n
    # A person initiates a concrete action by pushing a stationary cart.
    c.rect(6,66,68,7,'T');d=round(14*min(1,t*1.35));x=12+d;c.rect(x,15,16,17,'E');c.rect(x,15,16,5,'h');poly(c,[(x,32),(x+16,32),(x+23,48),(x+4,53)],'B');line(c,[(x+6,51),(x+1,60),(x-3,65)],'D',5);line(c,[(x+17,48),(x+17,59),(x+24,65)],'D',5);line(c,[(x+15,35),(x+22,40),(x+29,39)],'E',4);line(c,[(x+28,39),(x+33,51)],'H',3);c.rect(x+31,45,20,14,'G');c.rect(x+34,59,7,7,'D');c.rect(x+46,59,6,7,'D');c.outline();return c


def frame_purpose(f,n):
    c=Canvas();t=f/n
    # An umbrella serves its intended purpose by protecting a person from rain.
    c.rect(6,7,68,66,'N');poly(c,[(12,33),(19,22),(31,16),(40,13),(49,16),(61,22),(68,33)],'R');line(c,[(40,33),(40,55),(45,55),(45,50)],'H',2);c.rect(29,38,19,17,'S');c.rect(29,38,19,5,'H');c.rect(25,55,26,12,'B');line(c,[(30,67),(30,72)],'D',4);line(c,[(46,67),(46,72)],'D',4);line(c,[(49,58),(43,53)],'S',3)
    for i,x in enumerate((8,18,29,52,63,72)):
        y=8+int((t*38+i*7)%29)
        if y<18 or x<12 or x>68:line(c,[(x,y),(x-2,y+5)],'C',2)
    c.rect(11,69,8,2,'C');c.rect(60,69,9,2,'C');c.outline();return c


def frame_target(f,n):
    c=Canvas();t=f/n
    # An arrow approaches and reaches the centre of a target.
    for r,col in ((27,'N'),(22,'W'),(16,'B'),(10,'R'),(4,'Y')):
        poly(c,[(44+round(r*cos(a*pi/24)),37+round(r*sin(a*pi/24))) for a in range(48)],col)
    u=min(1,t*1.35);x=18+round(26*u);y=63-round(26*u);line(c,[(x-13,y+13),(x,y)],'H',3);poly(c,[(x-7,y),(x,y),(x,y+7)],'D');poly(c,[(x-13,y+13),(x-17,y+10),(x-10,y+8)],'G');c.outline();return c


def frame_importance(f,n):
    c=Canvas();t=f/n
    # An essential item in a checklist receives special priority.
    c.rect(12,7,56,66,'W');c.rect(12,7,56,8,'B');
    for i,y in enumerate((23,38,53)):
        c.rect(18,y,9,9,'N');c.rect(32,y+2,29,3,'N');c.rect(32,y+7,17,2,'N')
    c.rect(15,35,50,16,'Y');c.rect(19,38,7,7,'W');line(c,[(19,41),(22,44),(28,37)],'G',2);c.rect(32,40,25,3,'D');c.rect(32,45,18,2,'D');d=round(2*sin(t*2*pi));poly(c,[(7,43),(12+d,38),(12+d,48)],'O');c.outline();return c


def frame_influence(f,n):
    c=Canvas();t=f/n
    # One person's example influences another person's action.
    for x,skin,hair,col in ((19,'E','h','B'),(61,'S','H','P')):
        c.rect(x-8,12,17,18,skin);c.rect(x-8,12,17,5,hair);c.rect(x-11,30,23,25,col);c.rect(x-8,55,7,18,'D');c.rect(x+2,55,7,18,'D')
    d=round(17*min(1,t*1.35));line(c,[(10,35),(5,26),(8,14)],'E',4);line(c,[(28,35),(34,42)],'E',4);line(c,[(52,35),(46,42-d//2),(49,42-d)],'S',4);line(c,[(70,35),(73,43)],'S',4);line(c,[(30,9),(48,9)],'O',2);poly(c,[(44,5),(52,9),(44,13)],'O');c.outline();return c


def frame_reaction(f,n):
    c=Canvas();t=f/n
    # A sudden sound produces a visible startled reaction.
    c.rect(8,30,16,21,'Y');poly(c,[(8,30),(10,22),(22,22),(24,30)],'Y');c.rect(13,51,6,5,'H');d=round(3*sin(t*6*pi));
    if t<.65:
        line(c,[(5,19),(9,14+d)],'O',2);line(c,[(26,18),(30,12-d)],'O',2);line(c,[(28,33),(34,33)],'O',2)
    u=min(1,max(0,(t-.15)*3));x=53+round(4*u);y=16-round(4*u);c.rect(x-10,y,21,24,'S');c.rect(x-10,y,21,6,'H');c.rect(x-5,y+11,3,3,'D');c.rect(x+3,y+11,3,3,'D');c.rect(x-3,y+18,7,3+round(2*u),'H');c.rect(x-12,y+24,25,21,'G');line(c,[(x-11,y+28),(x-17,y+33-round(10*u))],'S',4);line(c,[(x+11,y+28),(x+16,y+33-round(10*u))],'S',4);c.rect(x-8,y+45,7,73-y-45,'D');c.rect(x+2,y+45,7,73-y-45,'D');c.outline();return c


def frame_response(f,n):
    c=Canvas();t=f/n
    # A written message receives a corresponding reply.
    c.rect(6,8,48,25,'B');poly(c,[(12,33),(23,33),(15,40)],'B');c.rect(12,15,34,3,'W');c.rect(12,22,25,3,'W');u=min(1,max(0,(t-.2)*1.8));w=round(48*u)
    if w>0:
        c.rect(74-w,45,w,25,'G')
        if w>24:c.rect(74-w+6,52,w-12,3,'W');c.rect(74-w+6,59,w-19,3,'W')
        if w>35:poly(c,[(58,70),(69,70),(65,76)],'G')
    c.outline();return c


def frame_development(f,n):
    c=Canvas();t=f/n
    # An initial design develops from a sketch into a constructed model.
    for x in (6,30,54):c.rect(x,12,20,54,'L')
    line(c,[(9,42),(16,28),(23,42),(23,58),(9,58),(9,42)],'N',1);c.rect(33,40,14,18,'T');poly(c,[(31,40),(40,27),(49,40)],'R');c.rect(37,49,6,9,'H');c.rect(57,36,14,22,'T');poly(c,[(55,36),(64,22),(73,36)],'R');c.rect(61,47,6,11,'H');c.rect(58,39,4,5,'C');c.rect(66,39,4,5,'C');k=min(2,int(t*3));c.rect(6+k*24,69,20,4,'G');c.outline();return c

IDEAS_PURPOSE={
 'action':(frame_action,'A person initiates a concrete action by pushing a cart.'),
 'purpose':(frame_purpose,'An umbrella demonstrates its intended purpose by sheltering a person from rain.'),
 'target':(frame_target,'An arrow approaches the centre of a target.'),
 'importance':(frame_importance,'An essential checklist item is given special priority.'),
 'influence':(frame_influence,'One person imitates another person’s example.'),
 'reaction':(frame_reaction,'A sudden sound produces a startled physical reaction.'),
 'response':(frame_response,'A written message receives a corresponding reply.'),
 'development':(frame_development,'An initial design develops into a more complete model.'),
}
