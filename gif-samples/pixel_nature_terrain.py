"""Individually drawn natural landscapes and terrain features. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_hill(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(59,12,10,10,'Y');poly(c,[(5,59),(12,44),(23,29),(34,22),(45,24),(55,32),(65,47),(75,59),(75,74),(5,74)],'G');poly(c,[(34,22),(45,24),(55,32),(65,47),(75,59),(75,74),(43,74),(48,55),(45,39)],'g');line(c,[(18,74),(26,60),(38,51),(35,40),(34,25)],'T',3);d=round(3*sin(t*2*pi));poly(c,[(9+d,14),(14+d,9),(24+d,9),(30+d,14),(27+d,19),(10+d,19)],'W');c.outline();return c


def frame_valley(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');poly(c,[(5,12),(21,19),(32,35),(40,49),(40,74),(5,74)],'G');poly(c,[(75,10),(58,17),(48,32),(40,49),(40,74),(75,74)],'g');poly(c,[(5,12),(21,19),(32,35),(26,39),(14,30),(5,28)],'N');poly(c,[(75,10),(58,17),(48,32),(55,36),(66,28),(75,25)],'N');poly(c,[(37,47),(43,47),(47,58),(43,64),(55,74),(26,74),(37,63),(33,56)],'B');d=round(5*sin(t*2*pi));line(c,[(39,51),(38,56+d//2),(41,61),(36,68+d//2)],'C',2);line(c,[(15,48),(22,55),(27,65)],'Y',2);line(c,[(64,45),(56,57),(53,65)],'G',2);c.outline();return c


def frame_desert(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');r=9;poly(c,[(59+round(r*cos(a*pi/12)),19+round(r*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(5,44),(19,31),(33,28),(49,39),(62,34),(75,38),(75,74),(5,74)],'Y');poly(c,[(5,58),(22,46),(37,44),(52,54),(63,56),(75,49),(75,74),(5,74)],'T');poly(c,[(5,64),(20,57),(34,56),(45,61),(59,67),(75,62),(75,74),(5,74)],'y');c.rect(19,40,6,26,'g');line(c,[(21,52),(13,52),(13,44)],'g',4);line(c,[(23,48),(31,48),(31,40)],'g',4);d=round(7*sin(t*2*pi));line(c,[(39+d,61),(47+d,60)],'L',1);line(c,[(49-d,69),(59-d,68)],'L',1);c.outline();return c


def frame_coast(f,n):
    c=Canvas();t=f/n
    # An overhead shoreline shows the boundary between land and sea.
    c.rect(5,5,70,69,'B');poly(c,[(5,5),(37,5),(43,16),(34,29),(40,42),(32,56),(38,74),(5,74)],'Y');poly(c,[(5,5),(27,5),(33,16),(23,29),(30,42),(22,56),(28,74),(5,74)],'G');d=round(3*sin(t*2*pi));line(c,[(40+d,5),(46+d,16),(37+d,29),(43+d,42),(35+d,56),(41+d,74)],'W',3);line(c,[(52,18),(64,18)],'C',2);line(c,[(48,51),(66,51)],'C',2);c.outline();return c


def frame_ocean(f,n):
    c=Canvas();t=f/n
    # Open ocean extends uninterrupted to a distant horizon.
    c.rect(5,5,70,69,'C');c.rect(5,29,70,45,'B');c.rect(5,52,70,22,'b');line(c,[(5,29),(75,29)],'W',1)
    for i,(y,w) in enumerate(((35,13),(42,20),(51,25),(64,32))):
        x=10+int((t*18+i*11)%(60-w));line(c,[(x,y),(x+w//2,y-2),(x+w,y)],'C',2)
    c.outline();return c


def frame_countryside(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');poly(c,[(5,38),(24,22),(40,34),(56,22),(75,38),(75,74),(5,74)],'G');poly(c,[(5,55),(30,41),(52,41),(75,52),(75,74),(5,74)],'g');poly(c,[(33,74),(44,55),(49,44),(53,45),(49,57),(46,74)],'T');c.rect(12,32,19,19,'L');poly(c,[(9,32),(21,22),(34,32)],'R');c.rect(19,41,6,10,'H');c.rect(15,35,5,5,'B');c.rect(59,25,5,24,'H');poly(c,[(52,26),(61,15),(71,26),(68,36),(54,36)],'G');d=round(2*sin(t*2*pi));poly(c,[(8,12+d),(15,8+d),(26,8+d),(32,13+d),(27,18+d),(10,18+d)],'W');
    for x in (8,16,24):line(c,[(x,59),(x+8,69)],'Y',2)
    c.outline();return c


def frame_field(f,n):
    c=Canvas();t=f/n
    # A cultivated field shows long parallel crop rows receding into the distance.
    c.rect(5,5,70,69,'C');c.rect(5,26,70,48,'T');poly(c,[(5,26),(24,21),(43,26),(60,20),(75,26)],'G');
    for i in range(6):
        x=15+i*10;ex=round(40+(x-40)*1.5);line(c,[(x,29),(ex,74)],'H',3)
        for j in range(4):
            y=34+j*10;xx=round(x+(ex-x)*(y-29)/45);d=round(2*sin(t*2*pi+i+j));line(c,[(xx,y),(xx-2+d,y-5)],'G',2);line(c,[(xx,y),(xx+3+d,y-5)],'G',2)
    c.outline();return c


def frame_ground(f,n):
    c=Canvas();t=f/n
    # Feet rest on the ground surface, distinguished from the soil below it.
    c.rect(5,49,70,25,'T');c.rect(5,49,70,5,'G');
    for x,y in ((13,60),(31,69),(49,58),(66,67)):c.rect(x,y,5,3,'H')
    for x in (20,45):c.rect(x,7,13,28,'B');poly(c,[(x,33),(x+13,33),(x+13,39),(x+24,41),(x+24,48),(x,48)],'D');c.rect(x,45,24,4,'N')
    d=round(3*sin(t*2*pi));poly(c,[(9,23+d),(15,23+d),(15,37+d),(20,37+d),(12,47+d),(4,37+d),(9,37+d)],'O');c.outline();return c

NATURE_TERRAIN={
 'hill':(frame_hill,'A rounded grassy hill with a winding path and a passing cloud.'),
 'valley':(frame_valley,'Two elevated slopes surround a lower valley floor containing a river.'),
 'desert':(frame_desert,'An arid landscape with layered sand dunes, bright sun and a cactus.'),
 'coast':(frame_coast,'An overhead view of the boundary between land and sea, with moving surf.'),
 'ocean':(frame_ocean,'A broad expanse of open water extends to the horizon with moving surface waves.'),
 'countryside':(frame_countryside,'A rural landscape contains fields, hills, a farmhouse and trees.'),
 'field':(frame_field,'A cultivated field contains long parallel rows of growing crops.'),
 'ground':(frame_ground,'Feet rest on a highlighted ground surface above a visible soil cross-section.'),
}
