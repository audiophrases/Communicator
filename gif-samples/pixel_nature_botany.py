"""Individually drawn botanical and natural material concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_branch(f,n):
    c=Canvas();t=f/n
    # A branch extends from a partially visible trunk, with forked twigs and moving leaves.
    poly(c,[(6,7),(22,7),(24,28),(22,51),(25,74),(6,74)],'H');line(c,[(12,13),(14,32),(12,61)],'T',3);poly(c,[(19,42),(35,34),(49,25),(72,15),(75,21),(52,33),(37,44),(23,52)],'T');line(c,[(37,38),(33,20),(26,13)],'H',4);line(c,[(52,28),(58,39),(69,43)],'H',3);d=round(3*sin(t*2*pi));poly(c,[(26,15),(19,8+d),(27,5+d),(38,10+d),(33,19)],'G');poly(c,[(71,18),(64,8-d),(75,6-d),(76,15)],'G');poly(c,[(68,43),(60,48+d),(67,56+d),(76,47+d)],'g');line(c,[(25,45),(45,32),(68,20)],'L',2);c.outline();return c


def frame_leaf(f,n):
    c=Canvas();t=f/n
    # A single broad leaf flexes gently along its central vein.
    d=round(4*sin(t*2*pi));poly(c,[(14,62),(10,46),(17,28),(31,17),(49,10),(69+d,6),(72+d,26),(65,43),(50,56),(32,64)],'G');poly(c,[(14,62),(32,64),(50,56),(65,43),(72+d,26),(69+d,6),(42,35)],'g');line(c,[(7,73),(22,57),(42,35),(69+d,6)],'Y',3)
    for i in range(4):
        x=24+i*10;y=55-i*11;line(c,[(x,y),(x-10,y-11)],'Y',1);line(c,[(x,y),(x+13,y+1)],'Y',1)
    c.outline();return c


def frame_seed(f,n):
    c=Canvas();t=f/n
    # A bean seed splits at its seam as the first tiny root emerges.
    c.rect(5,53,70,21,'T');c.rect(5,53,70,5,'H');poly(c,[(21,28),(27,17),(40,12),(52,17),(60,29),(56,43),(43,51),(30,47),(21,39)],'O');poly(c,[(26,28),(32,20),(41,18),(48,22),(45,32),(34,39),(27,36)],'Y');line(c,[(50,20),(43,29),(46,39),(39,47)],'H',2);u=min(1,max(0,t-.25)*1.6);line(c,[(39,47),(39,49+round(10*u)),(34,49+round(16*u))],'L',3);c.outline();return c


def frame_grass(f,n):
    c=Canvas();t=f/n
    # Individual narrow grass blades bend in a passing breeze.
    c.rect(5,66,70,8,'T');c.rect(5,63,70,4,'g');
    for i,x in enumerate(range(8,74,6)):
        h=24+(i*11)%24;d=round(5*sin(t*2*pi+i*.38));poly(c,[(x-3,64),(x-4+d,64-h//2),(x+d,64-h),(x+3+d,64-h//2),(x+3,64)],'G' if i%2 else 'g');line(c,[(x,64),(x+d,65-h)],'Y',1)
    c.outline();return c


def frame_soil(f,n):
    c=Canvas();t=f/n
    # A cutaway shows dark fertile topsoil, roots, small stones and an earthworm.
    c.rect(6,15,68,58,'T');c.rect(6,15,68,27,'H');c.rect(6,12,68,5,'G');line(c,[(35,12),(35,29),(27,38)],'L',2);line(c,[(35,25),(45,32),(49,40)],'L',2);line(c,[(35,29),(37,44)],'L',2)
    for x,y in ((15,22),(55,23),(24,49),(61,56),(17,64),(42,60)):poly(c,[(x-3,y),(x,y-3),(x+4,y),(x+3,y+3),(x-3,y+3)],'N')
    d=round(3*sin(t*2*pi));line(c,[(12,35),(17,31+d),(23,35+d),(29,31)],'M',4);c.outline();return c


def frame_mud(f,n):
    c=Canvas();t=f/n
    # A boot sinks into thick wet mud, leaving an imprint and small splashes.
    poly(c,[(5,47),(19,42),(39,46),(57,41),(75,48),(73,66),(57,74),(18,73),(5,65)],'H');poly(c,[(12,54),(27,50),(48,53),(64,50),(69,59),(58,65),(22,65)],'T');d=round(12*min(1,t*1.5));poly(c,[(24,8+d),(46,8+d),(46,29+d),(58,32+d),(64,39+d),(61,48+d),(24,48+d)],'B');c.rect(24,8+d,22,6,'b');c.rect(24,44+d,38,5,'D');
    if .25<t<.7:
        q=round(8*sin((t-.25)/.45*pi));c.rect(15,48-q,5,4,'T');c.rect(65,49-q,5,4,'T');c.rect(9,53-q,3,3,'H')
    c.outline();return c


def frame_sand(f,n):
    c=Canvas();t=f/n
    # Fine golden grains trickle from a small mound to form another mound below.
    poly(c,[(10,26),(24,20),(35,8),(45,8),(56,20),(70,26),(66,31),(14,31)],'Y');poly(c,[(8,70),(21,62),(31,52),(44,48),(56,58),(72,69),(72,74),(8,74)],'T');poly(c,[(12,69),(23,63),(35,54),(44,52),(55,61),(68,69)],'Y')
    for i in range(9):x=37+(i*7)%7;y=32+int((t*32+i*5)%20);c.rect(x,y,2,2,'y')
    for x,y in ((20,26),(33,19),(48,19),(58,26),(24,66),(35,60),(50,64),(61,70)):c.rect(x,y,2,2,'L')
    c.outline();return c


def frame_rock(f,n):
    c=Canvas();t=f/n
    # A large angular natural rock is illuminated across its textured facets.
    poly(c,[(6,50),(14,28),(28,15),(45,10),(64,22),(74,46),(66,63),(51,72),(20,69)],'N');poly(c,[(14,28),(28,15),(45,10),(48,30),(32,43),(10,50)],'W');poly(c,[(48,30),(64,22),(74,46),(60,51),(51,72),(32,43)],'n');poly(c,[(10,50),(32,43),(51,72),(20,69)],'D');line(c,[(28,15),(31,27),(22,35)],'N',2);line(c,[(48,30),(42,38),(45,48),(36,55)],'D',2);d=round(9*sin(t*pi));line(c,[(17+d,28),(24+d,24),(29+d,22)],'L',2);c.outline();return c

NATURE_BOTANY={
 'branch':(frame_branch,'A forked tree branch extends from its trunk with moving leaves.'),
 'leaf':(frame_leaf,'A single broad green leaf flexes, displaying its central vein and smaller veins.'),
 'seed':(frame_seed,'A bean seed opens along its seam as the first tiny root emerges.'),
 'grass':(frame_grass,'Individual narrow green grass blades bend in a breeze.'),
 'soil':(frame_soil,'A cutaway shows fertile topsoil, plant roots, stones and an earthworm.'),
 'mud':(frame_mud,'A boot sinks into thick wet mud with small splashes.'),
 'sand':(frame_sand,'Fine golden grains trickle down and accumulate into a mound.'),
 'rock':(frame_rock,'A large angular rock displays distinct mineral facets and natural cracks.'),
}
