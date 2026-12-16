"""Individual planning, preparation and problem-solving actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_plan(f,n):
    c=Canvas();t=f/n
    # A weekly schedule is assembled by placing activities into calendar slots.
    c.rect(5,7,70,65,'N');c.rect(8,10,64,59,'W');c.rect(8,10,64,9,'B')
    for i in range(1,5):c.rect(8+i*12,20,1,48,'N')
    for y in (35,51):c.rect(8,y,64,1,'N')
    for i,(x,y,col) in enumerate(((11,24,'G'),(35,40,'P'),(59,56,'O'))):
        d=round(11*(1-min(1,max(0,t*2-i*.23))));c.rect(x,y-d,9,10,col);c.rect(x+2,y-d+2,5,2,'W')
    c.outline();return c


def frame_prepare(f,n):
    c=Canvas();t=f/n
    # Equipment is laid out before an upcoming cooking task.
    c.rect(5,8,70,66,'T');c.rect(10,12,60,58,'L');c.rect(13,17,18,24,'W');c.rect(16,21,12,4,'B');c.rect(16,29,10,2,'N');c.rect(16,34,8,2,'N');poly(c,[(40,16),(62,16),(65,24),(59,34),(43,34),(37,24)],'B');c.rect(44,22,14,4,'C')
    c.rect(14,48,21,15,'Y');c.rect(19,44,11,5,'O');d=round(15*(1-min(1,t*1.5)));line(c,[(46+d,57),(60+d,43)],'N',5);line(c,[(39+d,64),(48+d,55)],'H',7);c.outline();return c


def frame_intend(f,n):
    c=Canvas();t=f/n
    # A person has a specific destination in mind before beginning a journey.
    c.rect(8,41,26,24,'S');c.rect(8,41,26,6,'H');c.rect(23,51,4,4,'K');c.rect(5,65,32,10,'G');c.rect(31,35,5,5,'N');c.rect(37,27,6,6,'N');poly(c,[(37,9),(45,5),(67,5),(75,12),(75,31),(67,37),(45,37),(37,30)],'W');poly(c,[(43,28),(55,12),(70,28)],'N');poly(c,[(51,18),(55,12),(60,18)],'W');line(c,[(55,13),(55,7)],'H',1);c.rect(56,7,9,5,'R');d=round(3*sin(t*2*pi));line(c,[(36,57),(49+d,57)],'O',3);poly(c,[(45+d,51),(56+d,57),(45+d,63)],'O');c.outline();return c


def frame_aim(f,n):
    c=Canvas();t=f/n
    # A camera is aligned with a particular subject before taking a photograph.
    c.rect(49,12,24,31,'N');c.rect(52,15,18,25,'W');c.rect(57,21,8,8,'R');c.rect(60,29,3,7,'H');d=round(12*(1-min(1,t*1.5)));c.rect(7,40+d,31,20,'D');c.rect(13,35+d,13,5,'N');poly(c,[(38,44+d),(46,40+d),(46,60+d),(38,56+d)],'B');c.rect(12,44+d,7,5,'C');line(c,[(46,44+d),(61,25)],'O',2);line(c,[(46,56+d),(61,25)],'O',2);c.outline();return c


def frame_try(f,n):
    c=Canvas();t=f/n
    # A hand repeatedly attempts to fit a key into a lock, without opening it.
    c.rect(48,17,25,48,'N');c.rect(52,21,17,40,'D');c.rect(58,33,6,9,'K');poly(c,[(59,40),(63,40),(65,48),(57,48)],'K');d=round(11*sin(t*2*pi));x=14+d;poly(c,[(x,34),(x+11,34),(x+17,40),(x+17,49),(x+11,55),(x,55),(x-5,49),(x-5,40)],'Y');c.rect(x+2,41,7,7,'W');c.rect(x+17,43,23,5,'Y');c.rect(x+32,48,4,4,'Y');poly(c,[(5,59),(12,51),(22,51),(26,60),(20,69),(5,69)],'S');c.outline();return c


def frame_solve(f,n):
    c=Canvas();t=f/n
    # A tangled route is resolved into one clear connection between its endpoints.
    c.rect(5,5,70,69,'W');c.rect(10,35,8,8,'B');c.rect(62,35,8,8,'G');pts=[(18,39),(28,19),(52,19),(52,55),(28,55),(28,30),(52,30),(52,47),(37,47),(37,39),(62,39)];line(c,pts,'N',3)
    if t>.35:
        u=min(1,(t-.35)*2);c.rect(18,35,max(1,round(44*u)),8,'C');line(c,[(18,39),(18+round(44*u),39)],'G',3)
    if t>.8:line(c,[(28,62),(34,68),(47,56)],'G',3)
    c.outline();return c


def frame_investigate(f,n):
    c=Canvas();t=f/n
    # A magnifying glass moves across a set of physical clues.
    c.rect(5,7,70,66,'L');c.rect(11,14,23,29,'W');c.rect(15,18,15,4,'B');c.rect(15,27,12,2,'N');c.rect(15,33,14,2,'N');poly(c,[(50,13),(63,16),(67,30),(57,38),(46,32),(43,22)],'G');line(c,[(47,32),(61,18)],'g',2);c.rect(15,51,8,16,'H');c.rect(26,46,8,16,'H')
    x=25+round(26*sin(t*pi));y=34;r=15;line(c,[(x+10,y+11),(x+24,y+27)],'H',7);line(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(49)],'D',4);line(c,[(x-9,y-7),(x-5,y-11),(x+1,y-12)],'C',2);c.outline();return c


def frame_prove(f,n):
    c=Canvas();t=f/n
    # A balance demonstrates that two different sets of weights are equal.
    c.rect(36,15,8,51,'N');c.rect(24,66,32,6,'D');d=round(6*(1-min(1,t*1.4)));line(c,[(13,28+d),(40,22),(67,28-d)],'D',3)
    for x,y in ((13,28+d),(67,28-d)):
        line(c,[(x,y),(x-10,y+21),(x+10,y+21),(x,y)],'N',1);c.rect(x-12,y+21,24,4,'T')
    c.rect(5,37+d,16,12,'B');c.rect(56,39-d,10,10,'G');c.rect(66,39-d,10,10,'G')
    if t>.65:line(c,[(30,8),(50,8)],'G',3);line(c,[(30,13),(50,13)],'G',3)
    c.outline();return c

ACTIONS_PLANNING_REMAINING={
 'plan':(frame_plan,'A weekly schedule is assembled by placing activities in calendar slots.'),
 'prepare':(frame_prepare,'Ingredients and equipment are laid out before a cooking task.'),
 'intend':(frame_intend,'A person has a specific future destination in mind before travelling.'),
 'aim':(frame_aim,'A camera is deliberately aligned with a particular subject.'),
 'try':(frame_try,'A hand repeatedly attempts to insert a key into a lock.'),
 'solve':(frame_solve,'A confusing route is resolved into a clear connection.'),
 'investigate':(frame_investigate,'A magnifying glass examines several physical clues.'),
 'prove':(frame_prove,'A balance demonstrates equality between two different sets of weights.'),
}
