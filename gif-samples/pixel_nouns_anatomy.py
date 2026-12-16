"""Individually authored anatomical illustrations, pending visual review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_bone(f,n):
    c=Canvas();t=f/n
    # Long bone: flared ends, rounded joint surfaces and narrow shaft.
    poly(c,[(9,55),(6,48),(10,41),(17,39),(23,43),(48,20),(46,13),(50,6),(58,5),(64,11),(64,17),(72,20),(75,27),(71,34),(63,36),(57,30),(32,53),(33,61),(27,69),(19,68),(15,62),(9,63)],'W')
    line(c,[(20,50),(56,21)],'N',5)
    line(c,[(26,52),(55,28)],'T',2)
    d=round(2*sin(t*2*pi))
    line(c,[(12,45+d),(15,43+d),(19,45+d)],'L',3)
    line(c,[(54,10-d),(58,10-d),(61,14-d)],'L',3)
    c.outline();return c


def frame_brain(f,n):
    c=Canvas();t=f/n
    poly(c,[(13,36),(10,27),(14,17),(23,12),(30,7),(43,7),(50,10),(62,11),(69,20),(72,32),(69,43),(64,48),(65,58),(57,63),(48,60),(46,71),(39,71),(37,57),(24,56),(15,48)],'M')
    poly(c,[(42,46),(53,44),(64,48),(65,58),(57,63),(48,60),(46,71),(39,71),(37,57)],'m')
    for pts in [[(18,21),(26,18),(33,21),(31,29),(24,31)],[(39,12),(36,20),(41,28),(49,26),(52,19)],[(58,16),(62,25),(57,32),(63,38)],[(15,37),(24,36),(30,42),(26,49)],[(34,33),(40,38),(37,47),(45,51)],[(50,34),(47,42),(55,45)],[(48,53),(57,50),(61,55)]]:
        line(c,pts,'m',3)
    # Small traveling neural signal follows the existing cortical grooves.
    points=[(24,18),(31,23),(31,29),(40,38),(37,47),(45,51),(55,45),(63,38),(57,32),(52,19)]
    x,y=points[int(t*len(points))%len(points)];c.rect(x-1,y-1,4,4,'L')
    c.outline();return c


def frame_skin(f,n):
    c=Canvas();t=f/n
    # Cross section of the protective skin surface, with one hair follicle.
    poly(c,[(7,33),(19,30),(30,33),(42,30),(54,33),(66,30),(73,33),(73,70),(7,70)],'S')
    poly(c,[(7,33),(19,30),(30,33),(42,30),(54,33),(66,30),(73,33),(73,40),(66,37),(54,40),(42,37),(30,40),(19,37),(7,40)],'E')
    c.rect(8,41,64,15,'L');c.rect(8,57,64,12,'Y')
    for x in range(12,69,12):
        c.rect(x,59,7,6,'y')
    line(c,[(37,60),(33,48),(34,35),(30,23),(25,13)],'H',3)
    line(c,[(37,62),(42,58),(39,48)],'s',3)
    # Surface brackets indicate the outer protective layer rather than hair.
    d=round(3*sin(t*2*pi));line(c,[(8,20+d),(8,25+d),(72,25+d),(72,20+d)],'O',2)
    c.outline();return c


def frame_muscle(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    # Isolated muscle fibers taper into pale tendons at both ends.
    poly(c,[(7,35),(20,35),(20,45),(7,45)],'W')
    poly(c,[(60,35),(73,35),(73,45),(60,45)],'W')
    poly(c,[(16,35),(24,25-d),(35,20-d),(45,20-d),(56,25-d),(64,35),(64,45),(56,55+d),(45,60+d),(35,60+d),(24,55+d),(16,45)],'R')
    for y in (31,40,49):
        line(c,[(19,40),(30,y-d//2),(50,y-d//2),(61,40)],'r',3)
    line(c,[(27,29-d),(36,25-d),(45,25-d),(53,29-d)],'M',3)
    c.outline();return c


def frame_lip(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    # Facial context: nose and chin with clearly outlined upper and lower lips.
    poly(c,[(9,7),(71,7),(73,46),(64,62),(52,73),(28,73),(16,62),(7,46)],'E')
    line(c,[(40,9),(35,24),(39,28),(46,27)],'e',3)
    poly(c,[(16,43),(27,35),(34,33),(40,37),(46,33),(53,35),(64,43),(53,49+d),(40,51+d),(27,49+d)],'m')
    poly(c,[(16,43),(29,45),(40,46),(51,45),(64,43),(54,54+d),(40,58+d),(26,54+d)],'M')
    line(c,[(18,43),(29,44),(40,45),(51,44),(62,43)],'K',2)
    line(c,[(30,51+d),(40,53+d),(50,51+d)],'L',2)
    c.outline();return c


def frame_toe(f,n):
    c=Canvas();t=f/n
    # Top view of a bare foot with the big toe distinguished from the others.
    poly(c,[(23,75),(19,63),(21,48),(18,33),(14,19),(15,9),(20,5),(28,6),(33,11),(33,19),(36,12),(42,10),(47,14),(47,21),(50,16),(55,16),(59,21),(59,29),(63,24),(68,27),(70,33),(67,42),(64,55),(53,65),(49,75)],'S')
    poly(c,[(15,19),(14,12),(18,6),(26,5),(32,11),(33,24),(26,30),(19,27)],'Y')
    c.rect(19,9,10,8,'L')
    for x,y in ((39,14),(52,20),(64,29)):c.rect(x,y,5,5,'L')
    line(c,[(24,30),(32,36),(45,37),(56,35)],'s',2)
    d=round(2*sin(t*2*pi));poly(c,[(3,9+d),(9,9+d),(9,4+d),(16,13+d),(9,22+d),(9,17+d),(3,17+d)],'O')
    c.outline();return c


def frame_ankle(f,n):
    c=Canvas();t=f/n
    # Lower calf and foot in profile, with the ankle joint marked.
    poly(c,[(15,5),(38,5),(35,29),(37,39),(46,49),(62,51),(72,57),(75,64),(70,71),(44,71),(28,68),(18,72),(10,66),(9,53),(15,36)],'E')
    line(c,[(22,9),(21,30),(25,43),(19,54),(20,61)],'e',4)
    poly(c,[(27,34),(35,34),(40,40),(40,48),(33,53),(25,48),(24,40)],'Y')
    c.rect(29,38,5,6,'L')
    d=round(3*sin(t*2*pi));poly(c,[(60,14+d),(65,20+d),(49,37+d),(54,42+d),(39,43+d),(39,28+d),(44,33+d)],'O')
    c.outline();return c

NOUNS_ANATOMY={
 'bone':(frame_bone,'An isolated long bone with characteristic flared ends and a narrow shaft.'),
 'brain':(frame_brain,'A side-view brain with cortical folds, brainstem and a traveling neural signal.'),
 'skin':(frame_skin,'A cross-section showing skin layers, with an animated bracket identifying the outer surface.'),
 'muscle':(frame_muscle,'Red muscle fibers contract and relax between pale tendons.'),
 'lip':(frame_lip,'A close facial view showing the shape and subtle movement of the lips.'),
 'toe':(frame_toe,'A bare foot from above, with a highlighted big toe and small animated pointer.'),
 'ankle':(frame_ankle,'A lower calf and foot in profile with the ankle joint highlighted.'),
}
