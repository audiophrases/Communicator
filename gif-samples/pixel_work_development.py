"""Individually authored professional development illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_career(f,n):
    c=Canvas();t=f/n
    # A sequence of career milestones leads from initial study to professional responsibility.
    c.rect(6,58,21,15,'N');c.rect(27,42,23,31,'B');c.rect(50,26,24,47,'G');c.rect(10,48,13,10,'P');poly(c,[(7,47),(17,42),(27,47),(17,52)],'D');c.rect(32,29,13,13,'T');c.rect(35,25,7,5,'H');c.rect(55,14,14,12,'Y');c.rect(60,8,4,8,'O');u=min(1,t*1.35);x=9+round(49*u);y=41-round(34*u);poly(c,[(x,y),(x+8,y),(x+8,y-4),(x+14,y+3),(x+8,y+10),(x+8,y+6),(x,y+6)],'R');c.outline();return c


def frame_experience(f,n):
    c=Canvas();t=f/n
    # Repeated completed projects accumulate in a portfolio over time.
    c.rect(6,10,26,62,'T');c.rect(10,15,18,53,'L');c.rect(14,20,10,7,'N');c.rect(14,33,10,7,'N');c.rect(14,46,10,7,'N');c.rect(14,59,10,5,'N');k=min(4,int(t*5))
    for i in range(4):
        x=37+i*3;y=10+i*12;c.rect(x,y,28,21,'W');c.rect(x+3,y+3,22,4,'B');c.rect(x+3,y+10,15,2,'N');
        if i<k:line(c,[(x+16,y+14),(x+20,y+18),(x+25,y+10)],'G',2)
    c.outline();return c


def frame_experienced(f,n):
    c=Canvas();t=f/n
    # A worker with a portfolio of completed jobs demonstrates confident handling of a tool.
    c.rect(8,10,17,18,'E');c.rect(8,10,17,5,'h');c.rect(6,28,24,27,'B');c.rect(10,55,7,17,'D');c.rect(22,55,7,17,'D');c.rect(37,7,36,31,'W');c.rect(37,7,36,5,'G')
    for i in range(3):
        y=17+i*7;line(c,[(40,y),(43,y+3),(48,y-2)],'G',2);c.rect(52,y,16,2,'N')
    c.rect(37,61,36,11,'T');c.rect(47,44,16,17,'N');d=round(4*sin(t*2*pi));line(c,[(28,33),(37,42),(48+d,47)],'E',4);line(c,[(47+d,48),(57,55)],'H',4);c.rect(53,53,9,5,'D');c.outline();return c


def frame_expert(f,n):
    c=Canvas();t=f/n
    # A specialist explains a precise technical solution to a learner.
    c.rect(6,7,68,33,'W');c.rect(11,12,25,23,'N');c.rect(15,16,17,15,'C');line(c,[(18,27),(22,20),(26,26),(30,17)],'D',2);c.rect(45,13,8,18,'Y');c.rect(42,27,14,5,'O');line(c,[(60,22),(64,26),(70,17)],'G',3);c.rect(28,37,17,16,'E');c.rect(28,37,17,5,'h');c.rect(24,53,25,21,'B');d=round(5*sin(t*2*pi));line(c,[(46,56),(53,44),(58+d,28)],'E',4);c.rect(8,47,12,13,'S');c.rect(8,47,12,4,'H');c.rect(5,60,18,14,'P');c.outline();return c


def frame_skill(f,n):
    c=Canvas();t=f/n
    # A hand precisely fits a shaped component into its matching slot.
    c.rect(8,46,64,26,'T');poly(c,[(27,48),(40,48),(40,55),(49,55),(49,65),(27,65)],'D');u=min(1,t*1.4);d=round(29*(1-u));poly(c,[(27,48-d),(40,48-d),(40,55-d),(49,55-d),(49,65-d),(27,65-d)],'B');poly(c,[(28,15),(35,7),(46,7),(55,15),(52,24),(47,26),(47,31-d//3),(40,31-d//3),(40,23),(34,27)],'S');line(c,[(41,24),(41,43-d)],'S',5);c.outline();return c


def frame_training(f,n):
    c=Canvas();t=f/n
    # A training instructor demonstrates a practical procedure to two trainees.
    c.rect(6,7,68,66,'L');c.rect(27,10,26,22,'W');c.rect(31,14,18,3,'B');c.rect(31,21,18,2,'N');c.rect(34,35,12,13,'E');c.rect(34,35,12,4,'H');c.rect(31,48,18,15,'G');d=round(3*sin(t*2*pi));line(c,[(48,49),(55,41),(49,25+d)],'E',3);c.rect(6,60,68,5,'T');
    for x,col,skin in ((16,'P','S'),(64,'B','E')):
        c.rect(x-5,42,11,12,skin);c.rect(x-5,42,11,4,'h');c.rect(x-8,54,17,19,col);c.rect(x-5,61,12,5,'W')
    c.outline();return c


def frame_trainer(f,n):
    c=Canvas();t=f/n
    # A sports trainer demonstrates an exercise with a handheld weight.
    c.rect(5,70,70,4,'N');c.rect(12,10,16,17,'E');c.rect(12,10,16,5,'h');c.rect(9,27,22,24,'G');c.rect(13,51,7,19,'D');c.rect(24,51,7,19,'D');d=round(10*(.5+.5*sin(t*2*pi)));line(c,[(30,30),(38,41),(43,38-d)],'E',5);c.rect(35,33-d,17,4,'D');c.rect(34,29-d,5,12,'N');c.rect(49,29-d,5,12,'N');c.rect(58,20,12,13,'S');c.rect(58,20,12,4,'A');c.rect(55,33,18,23,'B');line(c,[(59,56),(55,69)],'D',4);line(c,[(69,56),(73,69)],'D',4);line(c,[(55,36),(49,43),(48,35)],'S',3);c.outline();return c


def frame_instructor(f,n):
    c=Canvas();t=f/n
    # A practical instructor points to successive numbered steps on a demonstration board.
    c.rect(7,7,66,37,'W');c.rect(7,7,66,5,'B');k=min(2,int(t*3))
    for i in range(3):
        x=12+i*20;c.rect(x,16,16,22,'Y' if i==k else 'N');c.rect(x+3,20,10,7,'B');line(c,[(x+4,32),(x+7,35),(x+12,29)],'G',2)
    c.rect(15,46,14,13,'S');c.rect(15,46,14,4,'H');c.rect(12,59,21,15,'P');line(c,[(31,62),(39,50),(20+k*20,34)],'T',2);line(c,[(31,61),(38,51)],'S',4);c.outline();return c

WORK_DEVELOPMENT={
 'career':(frame_career,'Successive milestones represent progression from education through employment to professional responsibility.'),
 'experience':(frame_experience,'A portfolio accumulates evidence of completed professional projects.'),
 'experienced':(frame_experienced,'A worker with completed assignments demonstrates competent tool handling.'),
 'expert':(frame_expert,'A specialist explains a technical solution to a learner.'),
 'skill':(frame_skill,'A hand precisely fits a shaped component into its matching slot.'),
 'training':(frame_training,'An instructor demonstrates a practical procedure to two trainees.'),
 'trainer':(frame_trainer,'A sports trainer demonstrates a weighted exercise.'),
 'instructor':(frame_instructor,'A practical instructor guides a learner through successive demonstration steps.'),
}
