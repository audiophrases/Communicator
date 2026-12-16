"""Individually drawn tools, fasteners and everyday hardware. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_key(f,n):
    c=Canvas();t=f/n
    # A brass key with an oval bow, open center, shaft and distinct teeth.
    poly(c,[(9,23),(17,11),(31,8),(43,15),(49,27),(44,38),(33,45),(19,44),(9,35)],'Y');poly(c,[(13,25),(20,17),(31,15),(39,22),(40,32),(31,38),(20,37),(13,31)],'y');poly(c,[(18,25),(23,21),(31,21),(35,26),(33,33),(23,33),(18,30)],'W')
    poly(c,[(34,40),(43,32),(73,62),(68,67),(63,62),(59,67),(54,62),(58,57),(52,51),(47,56)],'Y');line(c,[(44,39),(66,61)],'L',3);d=round(2*sin(t*2*pi));line(c,[(16+d,15),(27+d,12)],'L',2);c.outline();return c


def frame_tool(f,n):
    c=Canvas();t=f/n
    # A toolbox holds a hammer, screwdriver and open-ended spanner.
    poly(c,[(14,15),(26,6),(41,8),(43,18),(33,23),(20,21)],'N');line(c,[(26,18),(20,48)],'H',8);line(c,[(50,10),(43,45)],'N',4);poly(c,[(46,6),(55,8),(52,23),(43,21)],'R')
    d=round(3*sin(t*pi));poly(c,[(57,8-d),(66,10-d),(63,18-d),(70,23-d),(74,15-d),(77,25-d),(69,34-d),(60,31-d),(47,51),(40,46),(54,26-d),(53,16-d)],'N');line(c,[(58,32-d),(45,47)],'W',2)
    c.rect(6,43,68,31,'B');c.rect(6,43,68,6,'C');c.rect(10,66,60,8,'b');c.rect(34,53,12,8,'Y');c.outline();return c


def frame_nail(f,n):
    c=Canvas();t=f/n
    # A metal construction nail is shown against a piece of wood, using the clau sense.
    c.rect(9,58,62,15,'T');c.rect(9,58,62,4,'L');line(c,[(15,66),(33,64),(48,68),(65,65)],'H',1)
    d=round(5*sin(t*pi));poly(c,[(35,16+d),(44,16+d),(44,55+d),(40,64+d),(35,55+d)],'N');c.rect(37,20+d,3,33,'W');c.rect(25,11+d,29,8,'D');c.rect(27,11+d,25,3,'N');c.outline();return c


def frame_needle(f,n):
    c=Canvas();t=f/n
    # A silver sewing needle has a visible eye and a fine moving thread.
    poly(c,[(19,65),(48,13),(53,8),(59,9),(62,14),(59,20),(25,66),(16,73)],'N');line(c,[(24,60),(53,15)],'W',2);poly(c,[(52,11),(57,11),(59,14),(55,20),(51,18)],'D');d=round(4*sin(t*2*pi));line(c,[(55,15),(69,8),(74,23+d),(64,37+d),(43,42),(35,54),(46,63+d),(62,60+d),(70,68)],'R',2);c.outline();return c


def frame_pin(f,n):
    c=Canvas();t=f/n
    # An open safety pin has a spring coil and a clearly recognizable protective clasp.
    line(c,[(20,62),(15,57),(15,49),(21,44),(29,47),(31,55),(26,62),(20,62)],'N',4);line(c,[(26,48),(55,12)],'D',4);poly(c,[(51,10),(58,6),(67,10),(69,20),(62,25),(55,21)],'N');c.rect(59,12,5,7,'D')
    d=round(5*sin(t*pi));line(c,[(26,60),(65+d,34-d)],'N',4);line(c,[(30,56),(65+d,34-d)],'W',1);poly(c,[(65+d,34-d),(59+d,35-d),(63+d,39-d)],'D');c.outline();return c


def frame_rope(f,n):
    c=Canvas();t=f/n
    # A thick coiled rope shows several twisted strands and a loose end.
    for i in range(3):
        y=33+i*9;pts=[(40+round(27*cos(a*pi/24)),y+round(12*sin(a*pi/24))) for a in range(49)];line(c,pts,'H',8);line(c,pts,'T',5)
        for a in range(0,48,5):x0,y0=pts[a];line(c,[(x0-2,y0-2),(x0+2,y0+2)],'L',1)
    d=round(3*sin(t*2*pi));line(c,[(63,55),(72,62+d),(64,70+d),(48,68)],'H',8);line(c,[(63,55),(72,62+d),(64,70+d),(48,68)],'T',5);line(c,[(48,65),(42,63),(43,69),(40,72)],'L',2);c.outline();return c


def frame_chain(f,n):
    c=Canvas();t=f/n
    # Interlocking metal links form a chain hanging diagonally across the frame.
    for i in range(5):
        x=15+i*12;y=13+i*13;d=round(2*sin(t*2*pi+i*.7));a=pi/4 if i%2==0 else -pi/4
        pts=[]
        for k in range(33):
            b=k*pi/16;u=12*cos(b);v=5*sin(b);pts.append((x+d+round(u*cos(a)-v*sin(a)),y+round(u*sin(a)+v*cos(a))))
        line(c,pts,'D',6);line(c,pts,'N',3);line(c,pts[:7],'W',1)
    c.outline();return c


def frame_string(f,n):
    c=Canvas();t=f/n
    # Fine string unwinds from a small wooden spool, distinct from thick rope.
    c.rect(15,18,40,44,'T');c.rect(19,22,32,36,'L');c.rect(10,13,50,8,'H');c.rect(10,59,50,8,'H');c.rect(29,15,12,4,'D')
    for i in range(9):line(c,[(19,23+i*4),(50,27+i*4)],'T',2)
    d=round(4*sin(t*2*pi));line(c,[(50,36),(66,33),(72,42+d),(66,52+d),(53,51),(48,62),(57,74),(73,70-d)],'T',2);c.outline();return c

THINGS_TOOLS={
 'key':(frame_key,'A brass key has a recognizable bow, shaft and toothed end.'),
 'tool':(frame_tool,'A toolbox contains three distinct hand tools: a hammer, screwdriver and spanner.'),
 'nail':(frame_nail,'A pointed construction nail is positioned against wood, using the hardware sense of clau.'),
 'needle':(frame_needle,'A sewing needle with a visible eye carries a fine red thread.'),
 'pin':(frame_pin,'An open metal safety pin shows its spring and protective clasp, using the imperdible sense.'),
 'rope':(frame_rope,'A thick twisted rope is coiled with a loose moving end.'),
 'chain':(frame_chain,'Five interlocking metal links hang diagonally and move slightly.'),
 'string':(frame_string,'Fine string unwinds from a wooden spool.'),
}
