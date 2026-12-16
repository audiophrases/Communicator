"""Individually authored abstract concepts illustrated through concrete actions. Pending review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ability(f,n):
    c=Canvas();t=f/n
    # A person demonstrates the ability to balance several objects.
    c.rect(28,16,24,22,'E');c.rect(28,16,24,6,'h');c.rect(33,26,3,3,'D');c.rect(44,26,3,3,'D');line(c,[(35,32),(40,35),(45,32)],'H',1);c.rect(24,38,32,24,'G');c.rect(29,62,9,11,'D');c.rect(43,62,9,11,'D');line(c,[(25,42),(14,37),(12,25)],'E',5);line(c,[(55,42),(66,37),(68,25)],'E',5);line(c,[(9,23),(71,23)],'T',3)
    for i,x in enumerate((16,40,64)):
        y=16-round(3*sin(t*2*pi+i));poly(c,[(x+round(6*cos(a*pi/12)),y+round(6*sin(a*pi/12))) for a in range(24)],('B','R','Y')[i])
    c.outline();return c


def frame_achievement(f,n):
    c=Canvas();t=f/n
    # A completed project receives an achievement medal.
    c.rect(8,9,44,59,'W');c.rect(8,9,44,7,'B');c.rect(14,22,32,3,'N');c.rect(14,30,26,3,'N');c.rect(14,39,32,20,'L');poly(c,[(16,56),(24,44),(31,51),(40,42),(45,56)],'G');d=round(4*sin(t*2*pi));poly(c,[(53,11),(60,11),(67,38+d),(60,44+d)],'R');poly(c,[(72,11),(65,11),(57,38+d),(64,44+d)],'B');poly(c,[(62+round(12*cos(a*pi/12)),49+d+round(12*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(62,40+d),(65,46+d),(71,46+d),(66,50+d),(68,56+d),(62,52+d),(56,56+d),(58,50+d),(53,46+d),(59,46+d)],'W');c.outline();return c


def frame_ambition(f,n):
    c=Canvas();t=f/n
    # A person looks upward toward a difficult, distant goal.
    poly(c,[(7,72),(25,48),(36,54),(61,15),(73,72)],'N');poly(c,[(49,34),(61,15),(69,34),(61,29),(56,34)],'W');c.rect(60,7,2,12,'H');c.rect(62,7,12,8,'R');c.rect(12,40,13,14,'S');c.rect(12,40,13,4,'H');c.rect(9,54,19,12,'B');c.rect(12,66,6,7,'D');c.rect(20,66,6,7,'D');d=round(3*sin(t*2*pi));line(c,[(25,54),(33,46),(37,38+d)],'S',3);line(c,[(30,36),(47,20)],'O',2);poly(c,[(39,20),(49,18),(47,28)],'O');c.outline();return c


def frame_challenge(f,n):
    c=Canvas();t=f/n
    # A person confronts a high obstacle while following a marked path.
    c.rect(5,68,70,5,'T');c.rect(48,18,24,50,'N');c.rect(48,18,24,5,'D');c.rect(10,31,15,16,'E');c.rect(10,31,15,5,'h');c.rect(7,47,21,16,'G');c.rect(10,63,7,5,'D');c.rect(20,63,7,5,'D');d=round(4*sin(t*2*pi));line(c,[(27,49),(35,40),(39,32+d)],'E',4);line(c,[(33,61),(40,61),(40,12),(65,12)],'O',2);poly(c,[(61,8),(70,12),(61,16)],'O');c.outline();return c


def frame_effort(f,n):
    c=Canvas();t=f/n
    # A person strains to push a heavy load uphill.
    poly(c,[(5,69),(73,39),(73,73),(5,73)],'T');d=round(6*sin(t*pi));x=43+d;y=35-round(d*.4);c.rect(x,y,23,23,'N');c.rect(x,y,23,5,'D');poly(c,[(18+d,27),(29+d,22),(35+d,31),(28+d,40),(17+d,37)],'E');poly(c,[(21+d,38),(33+d,34),(40+d,50),(23+d,55)],'B');line(c,[(32+d,37),(38+d,37),(x,43)],'E',5);line(c,[(25+d,53),(18+d,63),(10+d,67)],'D',5);line(c,[(33+d,51),(31+d,60),(39+d,61)],'D',5);c.rect(12+d,24,3,4,'C');c.outline();return c


def frame_progress(f,n):
    c=Canvas();t=f/n
    # A task advances across a sequence of completed milestones.
    c.rect(8,13,64,54,'W');c.rect(8,13,64,8,'B');u=min(1,t*1.35);k=min(4,int(u*5));
    for i in range(5):
        x=13+i*11;c.rect(x,33,8,11,'G' if i<=k else 'N')
        if i<=k:line(c,[(x+1,38),(x+3,41),(x+7,35)],'W',1)
    c.rect(13,54,54,7,'N');c.rect(13,54,round(54*u),7,'G');c.outline();return c


def frame_improvement(f,n):
    c=Canvas();t=f/n
    # A corrected drawing demonstrates improvement compared with an earlier attempt.
    for x in (6,43):c.rect(x,9,31,60,'W');c.rect(x,9,31,5,'B')
    line(c,[(13,50),(12,30),(25,26),(31,36),(28,50),(13,50)],'N',3);line(c,[(13,30),(22,18),(31,36)],'N',2);c.rect(21,43,5,7,'N');c.rect(48,34,21,21,'G');poly(c,[(46,34),(58,21),(71,34)],'R');c.rect(56,43,7,12,'H');c.rect(50,38,5,5,'W');c.rect(64,38,4,5,'W');d=round(2*sin(t*2*pi));line(c,[(48,60),(53,64),(67,57+d)],'G',3);c.outline();return c


def frame_success(f,n):
    c=Canvas();t=f/n
    # A completed objective ends with a raised trophy and celebratory marks.
    d=round(4*sin(t*pi));poly(c,[(21,13-d),(59,13-d),(55,36-d),(48,44-d),(32,44-d),(25,36-d)],'Y');line(c,[(23,19-d),(13,19-d),(13,30-d),(25,36-d)],'y',4);line(c,[(57,19-d),(67,19-d),(67,30-d),(55,36-d)],'y',4);c.rect(36,44-d,8,13,'Y');c.rect(27,57-d,26,6,'y');c.rect(21,63-d,38,9,'H')
    for x,y in ((10,9),(68,8),(9,45),(70,43)):
        r=2+round(2*(.5+.5*sin(t*4*pi+x)));line(c,[(x-r,y),(x+r,y)],'O',2);line(c,[(x,y-r),(x,y+r)],'O',2)
    c.outline();return c

IDEAS_ACHIEVEMENT={
 'ability':(frame_ability,'A person demonstrates an ability by balancing several objects.'),
 'achievement':(frame_achievement,'A completed project receives an achievement medal.'),
 'ambition':(frame_ambition,'A person looks towards a distant, elevated goal.'),
 'challenge':(frame_challenge,'A person confronts a substantial obstacle on a marked route.'),
 'effort':(frame_effort,'A person strains to push a heavy object uphill.'),
 'progress':(frame_progress,'A task advances through successive milestones.'),
 'improvement':(frame_improvement,'A refined drawing is compared with an earlier attempt.'),
 'success':(frame_success,'A completed objective is celebrated with a trophy.'),
}
