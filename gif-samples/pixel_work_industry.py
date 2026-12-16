"""Individually authored industrial production and commerce illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_factory(f,n):
    c=Canvas();t=f/n
    # A factory building has sawtooth roofs, chimneys and an active loading entrance.
    c.rect(6,70,68,4,'N');c.rect(9,31,62,39,'N');poly(c,[(9,31),(9,20),(29,31),(29,20),(49,31),(49,20),(71,31)],'D');c.rect(55,8,7,23,'R');c.rect(65,13,6,18,'R');c.rect(13,36,13,12,'C');c.rect(32,36,13,12,'C');c.rect(51,36,15,12,'C');c.rect(25,54,30,16,'D');c.rect(28,57,24,13,'T');d=round(13*t);c.rect(11+d,62,12,8,'Y');c.rect(13+d,70,3,3,'D');c.rect(19+d,70,3,3,'D');c.outline();return c


def frame_industry(f,n):
    c=Canvas();t=f/n
    # Three industrial facilities represent manufacturing as an economic sector.
    c.rect(5,6,70,68,'L');c.rect(5,64,70,10,'N');c.rect(8,30,21,34,'N');poly(c,[(8,30),(8,21),(18,30),(18,21),(29,30)],'D');c.rect(11,14,5,16,'R');c.rect(11,39,14,9,'C');c.rect(34,22,17,42,'T');c.rect(39,12,7,10,'D');c.rect(38,28,9,10,'C');c.rect(38,43,9,10,'C');poly(c,[(55,33),(65,25),(72,33),(72,64),(55,64)],'B');c.rect(58,40,11,11,'C');c.rect(59,54,9,10,'D');k=min(2,int(t*3));c.rect((8,34,55)[k],67,(21,17,17)[k],4,'Y');c.outline();return c


def frame_production(f,n):
    c=Canvas();t=f/n
    # Raw material passes along an assembly line and emerges as finished products.
    c.rect(5,51,70,16,'D');c.rect(8,54,64,9,'N');
    for i in range(8):c.rect(9+i*8,56,5,5,'W')
    c.rect(9,67,6,6,'D');c.rect(65,67,6,6,'D');c.rect(30,8,20,18,'B');c.rect(34,26,12,9,'N');d=round(12*max(0,sin(t*2*pi)));c.rect(37,34,6,7+d,'D');c.rect(32,40+d,16,5,'Y');x=7+round(17*t);c.rect(x,40,12,11,'T');x2=51+round(10*t);c.rect(x2,38,12,13,'G');c.rect(x2+3,41,6,3,'W');c.outline();return c


def frame_producer(f,n):
    c=Canvas();t=f/n
    # A producer supervises a film shoot while holding a production checklist.
    c.rect(6,7,68,66,'L');c.rect(11,10,16,17,'E');c.rect(11,10,16,5,'h');c.rect(8,27,22,26,'D');c.rect(12,53,7,19,'N');c.rect(23,53,7,19,'N');c.rect(31,20,19,30,'W');c.rect(36,17,9,5,'H');
    for i in range(3):
        y=26+i*7;c.rect(40,y,7,2,'N')
        if i<=int(t*3):line(c,[(33,y),(35,y+2),(38,y-2)],'G',2)
    line(c,[(28,31),(34,35),(34,43)],'E',4);c.rect(55,18,16,15,'D');c.rect(49,22,7,7,'N');line(c,[(63,33),(56,58)],'D',3);line(c,[(63,33),(70,58)],'D',3);c.rect(55,58,16,4,'T');c.outline();return c


def frame_printing(f,n):
    c=Canvas();t=f/n
    # A printing press produces repeated sheets with the same coloured design.
    c.rect(8,9,64,44,'N');c.rect(12,13,56,29,'D');c.rect(16,17,48,20,'B');c.rect(53,21,7,7,'G');c.rect(8,43,64,10,'D');c.rect(15,46,50,5,'K');d=round(19*min(1,t*1.35));c.rect(20,49,40,7+d,'W');
    if d>5:c.rect(24,53,32,3,'R')
    if d>10:c.rect(24,59,15,4,'B');c.rect(42,59,14,4,'Y')
    if d>16:c.rect(24,66,32,2,'N')
    c.rect(8,53,8,19,'N');c.rect(64,53,8,19,'N');c.outline();return c


def frame_export(f,n):
    c=Canvas();t=f/n
    # A consignment leaves the domestic warehouse on an outbound ship.
    c.rect(5,46,70,28,'B');c.rect(5,11,28,35,'N');poly(c,[(5,11),(19,5),(33,11)],'D');c.rect(11,23,16,23,'D');c.rect(12,30,14,16,'T');x=32+round(10*t);poly(c,[(x,55),(x+31,55),(x+25,67),(x+6,67)],'R');c.rect(x+3,44,12,11,'Y');c.rect(x+16,44,12,11,'G');c.rect(x+21,36,7,8,'W');poly(c,[(37,17),(58,17),(58,11),(72,23),(58,35),(58,29),(37,29)],'O');c.outline();return c


def frame_import(f,n):
    c=Canvas();t=f/n
    # An inbound ship brings a consignment toward a domestic warehouse.
    c.rect(5,46,70,28,'B');c.rect(47,11,28,35,'N');poly(c,[(47,11),(61,5),(75,11)],'D');c.rect(53,23,16,23,'D');c.rect(54,30,14,16,'T');x=5+round(12*t);poly(c,[(x,55),(x+31,55),(x+25,67),(x+6,67)],'G');c.rect(x+3,44,12,11,'P');c.rect(x+16,44,12,11,'Y');c.rect(x+3,36,7,8,'W');poly(c,[(8,17),(29,17),(29,11),(43,23),(29,35),(29,29),(8,29)],'C');c.outline();return c


def frame_trade(f,n):
    c=Canvas();t=f/n
    # Two trading partners exchange goods and payment in opposite directions.
    c.rect(7,10,19,23,'N');c.rect(54,10,19,23,'N');
    for x,col in ((7,'R'),(54,'B')):
        c.rect(x,10,19,6,col);c.rect(x+4,20,11,13,'C')
    c.rect(7,58,19,15,'T');c.rect(54,58,19,15,'G');u=min(1,t*1.35);x=14+round(48*u);c.rect(x-8,38,16,12,'T');c.rect(x-2,38,4,12,'L');xx=66-round(48*u);c.rect(xx-8,52,16,9,'G');c.rect(xx-5,54,10,5,'L');poly(c,[(29,22),(44,22),(44,18),(51,25),(44,32),(44,28),(29,28)],'O');poly(c,[(51,65),(36,65),(36,61),(29,68),(36,75),(36,71),(51,71)],'B');c.outline();return c

WORK_INDUSTRY={
 'factory':(frame_factory,'A factory building has a sawtooth roof, chimneys and a loading entrance.'),
 'industry':(frame_industry,'Several industrial facilities represent manufacturing as an economic sector.'),
 'production':(frame_production,'An assembly line transforms raw material into finished products.'),
 'producer':(frame_producer,'A film producer supervises a shoot and checks production tasks.'),
 'printing':(frame_printing,'A printing press produces a printed sheet.'),
 'export':(frame_export,'Goods leave a domestic warehouse on an outbound ship.'),
 'import':(frame_import,'An inbound ship delivers goods toward a domestic warehouse.'),
 'trade':(frame_trade,'Trading partners exchange goods for payment.'),
}
