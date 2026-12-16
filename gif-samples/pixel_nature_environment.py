"""Individual environmental processes and concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_earthquake(f,n):
    c=Canvas();t=f/n
    # A building shakes as a jagged fissure opens across the ground beneath it.
    c.rect(5,57,70,17,'T');d=round(3*sin(t*12*pi));poly(c,[(20,57),(32,64),(28,68),(41,74),(49,74),(36,66),(40,62),(30,57)],'D');c.rect(22+d,18,36,39,'L');poly(c,[(17+d,19),(40+d,5),(63+d,19)],'R');c.rect(29+d,26,8,11,'B');c.rect(44+d,26,8,11,'B');c.rect(36+d,41,10,16,'H');line(c,[(39+d,20),(35+d,31),(42+d,38),(39+d,49)],'H',2)
    if int(t*8)%2==0:
        line(c,[(12,24),(8,31),(12,38)],'O',2);line(c,[(68,24),(72,31),(68,38)],'O',2)
    c.outline();return c


def frame_hurricane(f,n):
    c=Canvas();t=f/n
    # A satellite-style view shows a large rotating storm with a distinct central eye.
    c.rect(5,5,70,69,'B');c.rect(5,58,14,16,'G');poly(c,[(5,42),(14,46),(22,60),(19,74),(5,74)],'G');
    for i in range(4):
        pts=[]
        for j in range(34):
            a=j*.115+i*pi/2+t*2*pi;r=8+j*.66;pts.append((40+round(r*cos(a)),38+round(r*sin(a))))
        line(c,pts,'W' if i%2==0 else 'N',8)
    poly(c,[(40+round(5*cos(a*pi/12)),38+round(5*sin(a*pi/12))) for a in range(24)],'b');c.outline();return c


def frame_climate(f,n):
    c=Canvas();t=f/n
    # Long-term climatic conditions are contrasted across two regions of the globe.
    c.rect(5,5,33,50,'C');c.rect(42,5,33,50,'N');c.rect(5,40,33,15,'Y');c.rect(42,40,33,15,'W');c.rect(11,10,12,12,'Y');poly(c,[(17,39),(23,29),(30,39)],'T');c.rect(56,28,5,19,'H');poly(c,[(49,30),(58,17),(68,30)],'G');poly(c,[(47,37),(58,23),(70,37)],'g');
    for i,x in enumerate((48,57,66)):y=8+int((t*13+i*7)%27);c.rect(x,y,2,2,'W')
    # Calendar pages under each region indicate recurring conditions rather than today's weather.
    for x,col in ((8,'O'),(45,'B')):
        c.rect(x,59,27,15,'W');c.rect(x,59,27,4,col)
        for j in range(4):c.rect(x+4+j*5,66,2,3,'N');c.rect(x+4+j*5,71,2,1,'N')
    c.outline();return c


def frame_mild(f,n):
    c=Canvas();t=f/n
    # A partly sunny day, a light breeze and a midpoint thermometer indicate mild weather.
    c.rect(5,5,70,69,'C');c.rect(5,62,70,12,'G');poly(c,[(25+round(9*cos(a*pi/12)),20+round(9*sin(a*pi/12))) for a in range(24)],'Y');d=round(3*sin(t*2*pi));poly(c,[(11+d,31),(16+d,25),(27+d,25),(32+d,20),(43+d,21),(49+d,28),(45+d,36),(14+d,36)],'W');c.rect(22,51,5,12,'H');poly(c,[(13,48),(22+d,39),(34+d,42),(36+d,51),(27,56),(14,55)],'G');c.rect(57,13,9,38,'W');c.rect(53,47,17,17,'W');c.rect(57,51,9,9,'G');c.rect(60,32,3,21,'G');
    for y in (18,25,32,39):c.rect(67,y,4,1,'D')
    c.outline();return c


def frame_farming(f,n):
    c=Canvas();t=f/n
    # A tractor pulls a plough along a cultivated field.
    c.rect(5,5,70,69,'C');c.rect(5,38,70,36,'T');
    for i in range(4):line(c,[(5,44+i*8),(75,44+i*8)],'H',2)
    x=19+round(8*sin(t*pi));c.rect(x,26,23,20,'G');c.rect(x+6,12,16,19,'G');c.rect(x+9,15,10,12,'C');c.rect(x+23,31,15,15,'g');c.rect(x+30,22,4,11,'D')
    for xx,yy,r in ((x+9,47,11),(x+31,50,7)):
        poly(c,[(xx+round(r*cos(a*pi/16)),yy+round(r*sin(a*pi/16))) for a in range(32)],'D');c.rect(xx-3,yy-3,7,7,'N');a=t*2*pi;line(c,[(xx,yy),(xx+round((r-2)*cos(a)),yy+round((r-2)*sin(a)))],'W',2)
    line(c,[(x,44),(x-10,52),(7,55)],'N',3);poly(c,[(7,55),(16,55),(12,63),(7,63)],'D');c.outline();return c


def frame_pollution(f,n):
    c=Canvas();t=f/n
    # Industrial smoke and contaminated discharge illustrate air and water pollution together.
    c.rect(5,5,70,69,'N');c.rect(5,53,70,21,'B');c.rect(8,28,35,25,'D');poly(c,[(8,28),(19,21),(19,28),(31,21),(31,28),(43,21),(43,28)],'D');c.rect(15,9,8,19,'H');c.rect(32,14,8,14,'H');c.rect(14,36,7,8,'Y');c.rect(27,36,7,8,'Y');
    for i in range(5):
        u=(t+i*.2)%1;x=19+round(29*u);y=10+round(7*sin(u*pi));r=4+round(4*u);poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'D')
    c.rect(39,44,16,7,'N');c.rect(49,44,6,13,'N');poly(c,[(49,56),(55,56),(61,60),(68,64),(74,65),(74,72),(52,68),(46,62)],'H');c.rect(62,59,5,3,'T');c.outline();return c


def frame_waste(f,n):
    c=Canvas();t=f/n
    # Discarded packaging and scraps accumulate in a rubbish bin.
    poly(c,[(13,34),(67,34),(61,73),(19,73)],'N');c.rect(10,31,60,7,'D');c.rect(22,43,4,23,'D');c.rect(37,43,4,23,'D');c.rect(52,43,4,23,'D');d=round(10*sin(t*pi));poly(c,[(18,13+d),(31,9+d),(37,16+d),(32,26+d),(20,23+d)],'T');line(c,[(23,14+d),(31,19+d)],'H',1);poly(c,[(45,6),(54,6),(54,12),(59,15),(59,29),(42,29),(42,15),(45,12)],'C');c.rect(45,5,9,4,'B');poly(c,[(34,30),(43,26),(49,30),(48,37),(37,39)],'G');c.outline();return c


def frame_environmental(f,n):
    c=Canvas();t=f/n
    # Human action protects the local environment: a hand places a young plant in the earth.
    c.rect(5,57,70,17,'T');c.rect(5,55,70,4,'G');poly(c,[(29,56),(34,48),(47,48),(52,56),(46,65),(34,65)],'H');d=round(9*(1-min(1,t*1.5)));line(c,[(40,54-d),(40,24-d)],'g',4);poly(c,[(40,36-d),(27,25-d),(19,27-d),(23,38-d),(33,42-d),(40,39-d)],'G');poly(c,[(40,29-d),(49,17-d),(61,16-d),(59,28-d),(49,34-d)],'G');poly(c,[(6,35),(18,32),(29,39),(35,46),(31,52),(19,49),(6,45)],'S');poly(c,[(74,35),(62,32),(51,39),(45,46),(49,52),(61,49),(74,45)],'E');c.outline();return c

NATURE_ENVIRONMENT={
 'earthquake':(frame_earthquake,'A building shakes over a stylized jagged ground fissure.'),
 'hurricane':(frame_hurricane,'A large rotating storm has a distinct central eye in a stylized satellite view.'),
 'climate':(frame_climate,'Recurring hot dry and cold snowy conditions are contrasted using calendar pages.'),
 'mild':(frame_mild,'A partly sunny day, light breeze and moderate thermometer reading indicate mild weather.'),
 'farming':(frame_farming,'A tractor pulls a plough across a cultivated field.'),
 'pollution':(frame_pollution,'Industrial smoke and contaminated discharge illustrate air and water pollution.'),
 'waste':(frame_waste,'Discarded packaging and scraps accumulate in a rubbish bin.'),
 'environmental':(frame_environmental,'Hands plant a young seedling as an example of environmental care.'),
}
