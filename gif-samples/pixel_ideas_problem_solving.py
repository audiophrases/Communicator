"""Individually authored problem-solving and planning concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_solution(f,n):
    c=Canvas();t=f/n
    # A missing puzzle piece fits precisely into its corresponding opening.
    c.rect(8,29,43,43,'B');c.rect(12,33,35,35,'b');c.rect(30,33,17,17,'L');c.rect(25,38,5,7,'L');c.rect(36,50,6,5,'L');u=min(1,t*1.35);x=55-round(25*u);y=8+round(25*u);c.rect(x,y,17,17,'Y');c.rect(x-5,y+5,5,7,'Y');c.rect(x+6,y+17,6,5,'Y');c.outline();return c


def frame_method(f,n):
    c=Canvas();t=f/n
    # A repeatable three-step planting procedure: add soil, place seed, water.
    for i,x in enumerate((5,30,55)):
        c.rect(x,16,20,47,'L');c.rect(x+3,45,14,5,'T');poly(c,[(x+4,50),(x+16,50),(x+14,60),(x+6,60)],'H');c.rect(x+5,43,10,3,'T')
    poly(c,[(7,25),(18,20),(21,26),(12,32)],'T');line(c,[(16,32),(13,42)],'T',2);c.rect(37,34,4,5,'H');c.rect(57,23,11,8,'B');line(c,[(68,26),(73,31)],'B',2);d=round(4*sin(t*4*pi));c.rect(67,35+d,2,4,'C');c.rect(64,39+d,2,3,'C')
    k=min(2,int(t*3));c.rect(5+k*25,67,20,5,'G');c.outline();return c


def frame_strategy(f,n):
    c=Canvas();t=f/n
    # A board-game plan uses a planned detour around obstacles to reach a goal.
    c.rect(7,7,66,66,'L')
    for i in range(1,6):line(c,[(7+i*11,7),(7+i*11,73)],'N',1);line(c,[(7,7+i*11),(73,7+i*11)],'N',1)
    for x,y in ((29,29),(40,29),(40,40)):c.rect(x+1,y+1,9,9,'D')
    c.rect(63,8,9,9,'R');pts=[(12,67),(12,23),(56,23),(56,12),(67,12)];line(c,pts,'O',2);u=min(1,t*1.35);k=min(3,int(u*4));q=min(1,u*4-k);a,b=pts[k],pts[k+1];x=round(a[0]+(b[0]-a[0])*q);y=round(a[1]+(b[1]-a[1])*q);c.rect(x-3,y-3,7,7,'B');c.outline();return c


def frame_technique(f,n):
    c=Canvas();t=f/n
    # A hand uses controlled brushstrokes to produce a painted pattern.
    c.rect(8,7,64,66,'W');c.rect(12,11,56,58,'L');pts=[(20,54),(26,35),(36,24),(46,35),(52,54)];u=min(1,t*1.35);k=min(3,int(u*4));q=min(1,u*4-k);a,b=pts[k],pts[k+1];x=round(a[0]+(b[0]-a[0])*q);y=round(a[1]+(b[1]-a[1])*q);line(c,pts[:k+1]+[(x,y)],'B',4);line(c,[(x,y),(x+8,y-10)],'T',3);line(c,[(x+8,y-10),(x+17,y-18)],'H',5);poly(c,[(x+10,y-19),(x+19,y-22),(x+23,y-13),(x+16,y-8),(x+9,y-12)],'S');c.outline();return c


def frame_difficulty(f,n):
    c=Canvas();t=f/n
    # A heavy box becomes increasingly difficult to raise onto a high shelf.
    c.rect(49,12,23,6,'T');c.rect(68,18,4,55,'H');c.rect(10,24,17,18,'E');c.rect(10,24,17,5,'h');c.rect(7,42,23,20,'B');c.rect(10,62,7,11,'D');c.rect(22,62,7,11,'D');d=round(8*sin(t*pi));c.rect(30,30-d,22,22,'N');c.rect(30,30-d,22,5,'D');line(c,[(28,46),(35,52-d),(40,49-d)],'E',4);c.rect(7,20-d//2,3,5,'C');line(c,[(15,37),(20,34),(24,37)],'H',1);c.outline();return c


def frame_trouble(f,n):
    c=Canvas();t=f/n
    # A bicycle has a visibly flat tyre, leaving its rider stranded.
    c.rect(6,69,68,4,'T');
    for cx in (18,58):
        pts=[(cx+round(13*cos(a*pi/24)),55+round((13 if cx==18 else 8)*sin(a*pi/24))) for a in range(49)];line(c,pts,'K',3)
    line(c,[(18,55),(30,33),(40,55),(18,55),(58,55),(45,27)],'R',3);line(c,[(27,32),(37,32)],'D',3);line(c,[(42,27),(52,27)],'D',3);c.rect(8,10,14,14,'S');c.rect(8,10,14,4,'H');c.rect(5,24,20,18,'G');d=round(3*sin(t*2*pi));line(c,[(23,27),(31,20),(27,12+d)],'S',3);line(c,[(12,20),(15,17),(19,20)],'H',1);line(c,[(60,36+d),(60,42+d)],'O',2);line(c,[(56,39+d),(64,39+d)],'O',2);c.outline();return c


def frame_error(f,n):
    c=Canvas();t=f/n
    # An incorrect answer on a worksheet is identified and corrected.
    from pixel_time_relative_days import digit
    c.rect(9,8,62,65,'W');c.rect(9,8,62,7,'B');digit(c,17,24,2,'D',2);line(c,[(29,29),(39,29)],'D',2);line(c,[(34,24),(34,34)],'D',2);digit(c,46,24,2,'D',2);line(c,[(18,46),(28,46)],'D',2);line(c,[(18,51),(28,51)],'D',2);digit(c,37,42,5 if t<.65 else 4,'R' if t<.65 else 'G',3)
    if t<.65:line(c,[(34,40),(49,60)],'R',2);line(c,[(49,40),(34,60)],'R',2)
    else:line(c,[(54,53),(58,58),(66,47)],'G',3)
    c.outline();return c


def frame_prediction(f,n):
    c=Canvas();t=f/n
    # A weather forecast anticipates tomorrow's rain before it occurs.
    c.rect(6,8,31,60,'W');c.rect(43,8,31,60,'W');c.rect(6,8,31,7,'B');c.rect(43,8,31,7,'B');c.rect(15,13,3,6,'N');c.rect(25,13,3,6,'N');c.rect(52,13,3,6,'N');c.rect(62,13,3,6,'N');
    poly(c,[(21+round(9*cos(a*pi/12)),32+round(9*sin(a*pi/12))) for a in range(24)],'Y');poly(c,[(47,35),(47,30),(52,27),(56,22),(63,24),(66,29),(71,31),(71,37),(47,37)],'N');d=round(5*(t%1));
    for x in (51,58,65):line(c,[(x,44+d),(x-2,49+d)],'B',2)
    line(c,[(29,58),(48,58)],'O',2);poly(c,[(43,53),(51,58),(43,63)],'O');c.outline();return c

IDEAS_PROBLEM_SOLVING={
 'solution':(frame_solution,'A missing puzzle piece fits into the corresponding opening.'),
 'method':(frame_method,'A repeatable three-step procedure shows how to plant a seed.'),
 'strategy':(frame_strategy,'A planned board-game route bypasses obstacles to reach a goal.'),
 'technique':(frame_technique,'Controlled brushstrokes demonstrate a painting technique.'),
 'difficulty':(frame_difficulty,'A person struggles to raise a heavy box onto a shelf.'),
 'trouble':(frame_trouble,'A bicycle with a flat tyre leaves its rider stranded.'),
 'error':(frame_error,'An incorrect arithmetic answer is identified and corrected.'),
 'prediction':(frame_prediction,'A weather forecast anticipates rain on the following day.'),
}
