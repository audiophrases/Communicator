"""Individual water, temperature and natural physical processes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bubble(f,n):
    c=Canvas();t=f/n
    # A transparent-looking soap bubble rises, with curved highlights and a thin coloured rim.
    x=40+round(4*sin(t*2*pi));y=43-round(8*sin(t*pi));r=25
    pts=[(x+round(r*cos(a*pi/40)),y+round(r*sin(a*pi/40))) for a in range(81)]
    line(c,pts,'C',3);line(c,[(x+round((r-2)*cos(a*pi/40)),y+round((r-2)*sin(a*pi/40))) for a in range(4,23)],'M',2);line(c,[(x+round((r-2)*cos(a*pi/40)),y+round((r-2)*sin(a*pi/40))) for a in range(40,59)],'P',2);line(c,[(x-16,y-8),(x-12,y-15),(x-6,y-18)],'W',4);c.rect(x-18,y+1,3,5,'C');c.outline();return c


def frame_flow(f,n):
    c=Canvas();t=f/n
    # Water moves continuously down a sloping channel around fixed rocks.
    poly(c,[(5,12),(24,12),(36,27),(44,46),(75,56),(75,73),(53,73),(28,55),(18,35),(5,30)],'B');line(c,[(5,12),(24,12),(36,27),(44,46),(75,56)],'T',5);line(c,[(5,30),(18,35),(28,55),(53,73)],'T',5);poly(c,[(34,33),(40,30),(47,36),(45,43),(37,44)],'N');poly(c,[(51,55),(58,51),(65,56),(62,63),(55,64)],'D')
    for i in range(6):
        u=(t+i/6)%1;x=round(8+64*u);y=round(21+44*u+5*sin(u*2*pi));line(c,[(x-3,y-2),(x+3,y+1)],'C',2)
    c.outline();return c


def frame_freeze(f,n):
    c=Canvas();t=f/n
    # Liquid water progressively changes into an ice cube inside the same container.
    c.rect(8,8,64,7,'N');c.rect(8,65,64,7,'N');c.rect(8,15,5,50,'N');c.rect(67,15,5,50,'N');poly(c,[(19,40),(30,38),(46,41),(60,38),(60,58),(19,58)],'B');u=min(1,max(0,(t-.15)*1.5));h=round(22*u)
    if h>0:
        poly(c,[(19,58-h),(60,58-h),(60,58),(19,58)],'C');line(c,[(19,58-h),(29,56-h),(39,59-h),(50,56-h),(60,58-h)],'W',2);line(c,[(24,57),(32,53),(39,57)],'W',2)
    for x,y in ((27,24),(49,24)):
        line(c,[(x-6,y),(x+6,y)],'C',2);line(c,[(x,y-6),(x,y+6)],'C',2);line(c,[(x-4,y-4),(x+4,y+4)],'C',2);line(c,[(x+4,y-4),(x-4,y+4)],'C',2)
    c.outline();return c


def frame_sink(f,n):
    c=Canvas();t=f/n
    c.rect(5,27,70,47,'B');line(c,[(5,27),(16,25),(27,27),(38,25),(49,27),(60,25),(75,27)],'C',3);u=min(1,t*1.35);y=9+round(43*u);poly(c,[(29,y),(44,y-3),(53,y+6),(50,y+17),(35,y+19),(25,y+9)],'N');poly(c,[(29,y),(44,y-3),(42,y+8),(25,y+9)],'W');poly(c,[(42,y+8),(53,y+6),(50,y+17),(35,y+19)],'D');
    if u>.35:
        for i in range(3):
            yy=round(y-5-i*7-4*sin(t*2*pi));xx=28+i*8;c.rect(xx,yy,4,4,'C')
    c.outline();return c


def frame_wave(f,n):
    c=Canvas();t=f/n
    # A curling ocean wave moves toward the shore and breaks into white foam.
    c.rect(5,5,70,69,'C');c.rect(5,64,70,10,'Y');d=round(5*sin(t*2*pi));poly(c,[(5,48),(17,43),(26+d,26),(39+d,13),(53+d,16),(62+d,25),(55+d,33),(44+d,31),(49+d,23),(38+d,25),(30+d,41),(38+d,55),(58,62),(75,60),(75,65),(5,65)],'B');poly(c,[(26+d,26),(39+d,13),(53+d,16),(62+d,25),(55+d,33),(44+d,31),(49+d,23),(38+d,25)],'W');line(c,[(12,57),(24,54),(37,58),(53,60),(66,58)],'C',3)
    for i in range(4):c.rect(55+i*5,35+round(6*sin(t*2*pi+i)),3,3,'W')
    c.outline();return c


def frame_flood(f,n):
    c=Canvas();t=f/n
    # Rising floodwater covers the lower storey of a house and its surrounding land.
    c.rect(5,5,70,69,'N');c.rect(5,65,70,9,'G');c.rect(23,28,34,37,'L');poly(c,[(17,29),(40,9),(63,29)],'R');c.rect(35,47,10,18,'H');c.rect(27,34,9,10,'B');c.rect(44,34,9,10,'B');y=64-round(22*min(1,t*1.4));c.rect(5,y,70,75-y,'B');line(c,[(5,y),(15,y-2),(27,y),(40,y-2),(53,y),(66,y-2),(75,y)],'C',2)
    for i in range(4):x=9+int((t*15+i*17)%55);c.rect(x,69-i%2*4,11,2,'W')
    c.outline();return c


def frame_liquid(f,n):
    c=Canvas();t=f/n
    # Liquid takes the shape of its container and pours into a differently shaped vessel.
    poly(c,[(7,8),(33,8),(30,33),(10,33)],'W');poly(c,[(10,19),(30,18),(28,30),(12,30)],'B');line(c,[(7,8),(10,33),(30,33),(33,8)],'N',2);poly(c,[(30,18),(38,22),(35,28),(29,25)],'B');poly(c,[(39,43),(74,43),(69,73),(44,73)],'W');u=min(1,t*1.3);y=69-round(13*u);poly(c,[(44,y),(55,y-1),(70,y),(68,70),(45,70)],'B');line(c,[(39,43),(44,73),(69,73),(74,43)],'N',3)
    for i in range(5):yy=26+int((t*28+i*6)%26);xx=35+round((yy-26)*.65);c.rect(xx,yy,4,5,'C')
    c.outline();return c


def frame_heat(f,n):
    c=Canvas();t=f/n
    # Heat radiates upward from a glowing metal plate beneath a thermometer.
    c.rect(8,60,45,11,'D');c.rect(10,56,41,7,'R');c.rect(13,57,35,3,'O');
    for i,x in enumerate((16,30,44)):
        pts=[(x+round(3*sin(t*2*pi+j*.8+i)),51-j*5) for j in range(8)];line(c,pts,'O',3)
    c.rect(60,12,8,43,'W');c.rect(62,15,4,36,'N');c.rect(56,48,16,19,'W');c.rect(59,51,10,13,'R');h=24+round(7*sin(t*2*pi));c.rect(62,51-h,4,h,'R');
    for y in range(19,46,6):c.rect(69,y,5,1,'D')
    c.outline();return c

NATURE_WATER={
 'bubble':(frame_bubble,'A round soap bubble rises with a thin coloured rim and reflected highlights.'),
 'flow':(frame_flow,'Water flows continuously down a sloping channel around fixed rocks.'),
 'freeze':(frame_freeze,'Liquid water changes progressively into a solid layer of ice.'),
 'sink':(frame_sink,'A heavy stone descends below the water surface toward the bottom.'),
 'wave':(frame_wave,'An ocean wave curls and breaks into white foam near the shore.'),
 'flood':(frame_flood,'Rising water progressively covers the lower part of a house.'),
 'liquid':(frame_liquid,'Water pours between differently shaped vessels and conforms to its container.'),
 'heat':(frame_heat,'Heat rises from a glowing plate while a thermometer indicates high temperature.'),
}
