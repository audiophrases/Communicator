"""Individually authored participation and extracurricular activities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_audience(f,n):
    c=Canvas();t=f/n
    c.rect(6,5,68,23,'D');c.rect(12,9,56,15,'P');c.rect(35,12,10,9,'S');c.rect(32,21,16,5,'B')
    for i,(x,y) in enumerate(((15,36),(40,36),(65,36),(15,59),(40,59),(65,59))):
        c.rect(x-8,y,17,14,('H','h','A')[i%3]);c.rect(x-11,y+14,23,7,('B','G','P')[i%3]);d=round(3*sin(t*4*pi+i));line(c,[(x-10,y+17),(x-13,y+8+d)],'S',3);line(c,[(x+10,y+17),(x+13,y+8-d)],'E',3)
    c.outline();return c


def frame_club(f,n):
    c=Canvas();t=f/n
    # Members of an organized chess club gather around a shared activity.
    c.rect(23,5,34,13,'B');c.rect(27,8,26,7,'W');c.rect(36,9,8,5,'B')
    for i,(x,y) in enumerate(((12,24),(40,19),(68,24))):
        c.rect(x-7,y,15,15,('S','E','S')[i]);c.rect(x-7,y,15,5,('H','h','A')[i]);c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');c.rect(x-9,y+15,19,17,'G');c.rect(x-2,y+18,5,5,'Y')
    poly(c,[(14,49),(66,49),(75,69),(5,69)],'T')
    for i in range(4):
        for j in range(4):c.rect(24+i*8,47+j*6,8,6,'W' if (i+j)%2==0 else 'D')
    for x,y,col in ((28,51,'H'),(44,63,'W'),(52,51,'H')):c.rect(x-2,y-3,5,5,col);c.rect(x-3,y+2,7,3,col)
    x=36+round(8*min(1,t*1.7));c.rect(x-2,56,5,5,'R');c.rect(x-3,61,7,3,'R');c.outline();return c


def frame_competition(f,n):
    c=Canvas();t=f/n
    # Two contestants race along separate lanes toward a trophy.
    c.rect(5,22,70,50,'T');c.rect(5,45,70,3,'W');c.rect(62,22,4,50,'W')
    for y in range(22,72,8):c.rect(62,y,4,4,'D')
    for i,(y,col) in enumerate(((30,'B'),(53,'R'))):
        x=10+round((40-i*7)*min(1,t*1.5));c.rect(x,y-5,8,8,'S');c.rect(x,y-5,8,2,'H');c.rect(x-1,y+3,10,9,col);d=round(4*sin(t*8*pi+i));line(c,[(x+2,y+12),(x+d,y+18)],'D',3);line(c,[(x+6,y+12),(x+8-d,y+18)],'D',3)
    poly(c,[(29,5),(51,5),(49,13),(43,17),(37,17),(31,13)],'Y');line(c,[(31,7),(25,7),(25,13),(34,15)],'y',2);line(c,[(49,7),(55,7),(55,13),(46,15)],'y',2);c.rect(38,17,5,4,'Y');c.rect(32,20,17,3,'T');c.outline();return c


def frame_take_part(f,n):
    c=Canvas();t=f/n
    # One person joins three existing participants in a shared table activity.
    for x,y,col,skin in ((13,15,'B','E'),(40,8,'P','S'),(67,15,'B','S')):
        c.rect(x-7,y,15,15,skin);c.rect(x-7,y,15,5,'H');c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');c.rect(x-9,y+15,19,16,col)
    poly(c,[(17,40),(63,40),(72,54),(63,63),(17,63),(8,54)],'T');c.rect(25,45,30,12,'W');c.rect(30,48,7,6,'R');c.rect(42,48,7,6,'G')
    x=62-round(22*min(1,t*1.7));c.rect(x-7,59,15,12,'h');c.rect(x-10,71,21,5,'G')
    if t<.6:line(c,[(54,70),(44,70)],'O',2);poly(c,[(48,65),(40,70),(48,75)],'O')
    else:line(c,[(x-9,70),(x-15,60),(x-8,53)],'E',4)
    c.outline();return c


def frame_activity(f,n):
    c=Canvas();t=f/n
    # A planned hands-on activity brings a learner, materials and an active task together.
    c.rect(7,8,27,25,'S');c.rect(7,8,27,7,'H');c.rect(13,21,4,4,'K');c.rect(26,21,4,4,'K');c.rect(5,33,31,34,'P')
    c.rect(6,66,68,7,'T');c.rect(43,38,28,27,'W');c.rect(46,41,9,9,'R');poly(c,[(58,51),(64,41),(69,51)],'G')
    d=round(13*(1-min(1,t*1.7)));x=48-d;y=55-d;c.rect(x,y,10,10,'B');line(c,[(31,44),(40,48),(x+4,y+3)],'S',5)
    c.rect(46,8,26,18,'N');c.rect(49,11,20,12,'W');c.rect(52,15,3,3,'G');c.rect(58,15,8,2,'D');c.outline();return c


def frame_talent(f,n):
    c=Canvas();t=f/n
    # An individual demonstrates exceptional musical ability, recognized by a star.
    c.rect(8,9,26,25,'E');c.rect(8,9,26,7,'h');c.rect(13,22,4,4,'K');c.rect(26,22,4,4,'K');line(c,[(15,29),(21,31),(27,29)],'K',1);c.rect(6,34,30,35,'B')
    c.rect(27,49,47,19,'D')
    for i in range(7):c.rect(29+i*6,51,5,15,'W')
    for i in (0,1,3,4):c.rect(32+i*6,50,4,9,'K')
    x=42+round(9*sin(t*4*pi));line(c,[(31,42),(37,47),(x,55)],'E',4)
    pts=[]
    for i in range(10):a=-pi/2+i*pi/5;r=16 if i%2==0 else 7;pts.append((57+round(r*cos(a)),23+round(r*sin(a))))
    poly(c,pts,'Y');c.rect(54,20,5,5,'W');c.outline();return c


def frame_talented(f,n):
    c=Canvas();t=f/n
    # A talented artist skillfully renders a recognizable portrait on an easel.
    c.rect(6,12,22,23,'S');c.rect(6,12,22,6,'A');c.rect(21,24,4,4,'K');c.rect(4,35,26,37,'G')
    c.rect(38,7,35,49,'T');c.rect(41,10,29,43,'W');c.rect(44,13,23,36,'C');poly(c,[(49,23),(61,23),(65,30),(62,40),(49,40),(46,30)],'E');c.rect(47,20,16,7,'h');c.rect(51,30,3,3,'K');c.rect(59,30,3,3,'K');line(c,[(52,36),(56,38),(61,36)],'K',1);c.rect(48,41,17,8,'P')
    line(c,[(42,56),(37,74)],'H',3);line(c,[(69,56),(74,74)],'H',3)
    d=round(3*sin(t*2*pi));line(c,[(26,43),(34,38),(43,35+d)],'S',5);line(c,[(43,35+d),(53,30+d)],'T',2)
    if t>.5:line(c,[(48,63),(53,68),(65,59)],'G',3)
    c.outline();return c


def frame_trip(f,n):
    c=Canvas();t=f/n
    # A school excursion travels by bus from the school toward a scenic destination.
    c.rect(5,47,70,26,'G');c.rect(5,57,70,14,'N');c.rect(5,63,70,2,'W');c.rect(7,19,24,27,'T');poly(c,[(4,19),(19,7),(34,19)],'R');c.rect(10,24,6,7,'C');c.rect(21,24,6,7,'C');c.rect(16,35,7,11,'H')
    poly(c,[(45,46),(59,12),(75,46)],'B');poly(c,[(52,29),(59,12),(66,29)],'W');poly(c,[(39,46),(49,28),(61,46)],'g')
    x=7+round(33*min(1,t*1.6));c.rect(x,46,34,16,'Y');c.rect(x+3,49,8,7,'C');c.rect(x+14,49,8,7,'C');c.rect(x+25,49,6,7,'C');c.rect(x+4,59,7,7,'D');c.rect(x+24,59,7,7,'D');c.outline();return c

SCHOOL_PARTICIPATION={
 'audience':(frame_audience,'An audience faces a stage and applauds a performer.'),
 'club':(frame_club,'Members wearing matching club badges gather around a chessboard.'),
 'competition':(frame_competition,'Two contestants race toward a finish line and trophy.'),
 'take part':(frame_take_part,'A person joins an existing group and contributes to its activity.'),
 'activity':(frame_activity,'A learner carries out a planned hands-on activity using task materials.'),
 'talent':(frame_talent,'An exceptional musical ability is recognized by a star.'),
 'talented':(frame_talented,'A skilled artist creates a recognizable portrait.'),
 'trip':(frame_trip,'A school excursion travels by bus toward a scenic destination.'),
}
