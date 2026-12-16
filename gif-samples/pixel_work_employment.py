"""Individually authored employment and recruitment scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_candidate(f,n):
    c=Canvas();t=f/n
    # A prospective employee waits outside an interview room with an application folder.
    c.rect(43,7,30,65,'T');c.rect(47,11,22,57,'H');c.rect(49,16,18,11,'W');c.rect(52,19,12,2,'N');c.rect(52,23,9,2,'N');c.rect(50,41,4,4,'Y');c.rect(14,12,16,17,'E');c.rect(14,12,16,5,'h');c.rect(11,29,22,23,'B');line(c,[(17,52),(17,63),(35,63)],'D',6);line(c,[(26,52),(27,59),(38,59)],'D',6);c.rect(8,52,24,5,'N');c.rect(10,57,4,15,'N');c.rect(28,57,4,15,'N');d=round(2*sin(t*2*pi));c.rect(23,36+d,17,14,'Y');c.rect(25,33+d,8,4,'O');line(c,[(30,32),(35,42+d)],'E',4);c.outline();return c


def frame_interview(f,n):
    c=Canvas();t=f/n
    # An interviewer and applicant exchange questions across a desk.
    for x,col,skin,hair in ((18,'D','S','H'),(62,'G','E','h')):
        c.rect(x-7,17,15,16,skin);c.rect(x-7,17,15,5,hair);c.rect(x-10,33,21,24,col);c.rect(x-6,57,6,15,'N');c.rect(x+3,57,6,15,'N')
    c.rect(25,48,30,24,'T');c.rect(22,45,36,5,'H');c.rect(31,35,18,12,'W');c.rect(34,38,12,2,'N');c.rect(34,42,9,2,'N');u=int(t*4)%2;x=10 if u==0 else 47;c.rect(x,5,23,10,'W');c.rect(x+5,9,13,2,'N');poly(c,[(x+8,15),(x+15,15),(x+11,20)],'W');line(c,[(28,37),(34,42),(39,40)],'S',3);line(c,[(52,37),(48,42),(45,39)],'E',3);c.outline();return c


def frame_employ(f,n):
    c=Canvas();t=f/n
    # A business representative welcomes a new employee by providing a workplace badge.
    for x,col,skin,hair in ((17,'D','E','h'),(63,'B','S','A')):
        c.rect(x-7,13,15,16,skin);c.rect(x-7,13,15,5,hair);c.rect(x-10,29,21,25,col);c.rect(x-6,54,6,18,'N');c.rect(x+3,54,6,18,'N')
    u=min(1,t*1.35);x=30+round(22*u);c.rect(x-7,33,15,19,'W');c.rect(x-7,33,15,4,'G');c.rect(x-3,40,7,6,'E');c.rect(x-4,48,9,2,'N');line(c,[(27,33),(32,44),(x-7,44)],'E',4);line(c,[(53,33),(49,43),(x+7,43)],'S',4);c.outline();return c


def frame_employee(f,n):
    c=Canvas();t=f/n
    # An identified employee works at an assigned computer workstation.
    c.rect(6,7,68,66,'L');c.rect(8,49,64,23,'T');c.rect(14,12,20,20,'S');c.rect(14,12,20,6,'A');c.rect(11,32,27,25,'B');c.rect(18,36,6,9,'W');c.rect(19,38,4,3,'N');c.rect(39,12,33,28,'D');c.rect(42,15,27,22,'C');c.rect(53,40,5,9,'N');c.rect(46,48,19,3,'D');c.rect(36,57,34,10,'N');
    for i in range(8):c.rect(38+i*4,59,3,2,'W');c.rect(38+i*4,63,3,2,'W')
    d=round(3*sin(t*6*pi));line(c,[(36,38),(43,47),(47+d,60)],'S',4);line(c,[(12,39),(23,52),(39-d,60)],'S',4);c.outline();return c


def frame_employer(f,n):
    c=Canvas();t=f/n
    # An employer distributes wage envelopes to two workers.
    c.rect(29,8,22,21,'E');c.rect(29,8,22,6,'h');c.rect(25,29,30,27,'D');poly(c,[(34,29),(46,29),(40,47)],'W');c.rect(38,31,4,13,'R')
    for i,(x,col) in enumerate(((15,'B'),(65,'G'))):
        c.rect(x-6,46,13,14,'S');c.rect(x-6,46,13,4,'H');c.rect(x-9,60,19,14,col);u=min(1,max(0,t*1.6-i*.2));xx=round(40+(x-40)*u);yy=36+round(12*u);c.rect(xx-7,yy,15,10,'Y');line(c,[(xx-7,yy),(xx,yy+5),(xx+7,yy)],'O',1)
    c.outline();return c


def frame_employment(f,n):
    c=Canvas();t=f/n
    # A signed employment document connects a worker to a regular workplace.
    c.rect(7,7,31,39,'W');c.rect(7,7,31,7,'B');c.rect(12,19,21,2,'N');c.rect(12,24,21,2,'N');c.rect(12,29,16,2,'N');line(c,[(12,38),(17,34),(21,40),(29,35)],'D',2);c.rect(47,10,26,34,'N');c.rect(51,14,7,7,'C');c.rect(62,14,7,7,'C');c.rect(51,25,7,7,'C');c.rect(62,25,7,7,'C');c.rect(56,34,8,10,'D');c.rect(32,50,16,12,'E');c.rect(32,50,16,4,'H');c.rect(29,62,22,12,'G');d=round(3*sin(t*2*pi));line(c,[(22,46),(22,49+d),(34,49+d)],'O',2);line(c,[(60,44),(60,50+d),(46,50+d)],'O',2);c.outline();return c


def frame_hire(f,n):
    c=Canvas();t=f/n
    # A recruiter selects one applicant from three individual candidate records.
    for i,x in enumerate((7,30,53)):
        c.rect(x,9,20,44,'W');c.rect(x,9,20,5,'B');c.rect(x+6,19,9,9,'S' if i%2 else 'E');c.rect(x+6,19,9,3,'H');c.rect(x+4,28,13,9,('G','P','B')[i]);c.rect(x+4,41,12,2,'N');c.rect(x+4,46,9,2,'N')
    u=min(1,t*1.4);d=round(18*u);poly(c,[(35,71-d),(45,71-d),(45,65-d),(51,65-d),(40,54-d),(29,65-d),(35,65-d)],'O')
    if u>.75:line(c,[(33,59),(39,65),(49,54)],'G',3)
    c.outline();return c


def frame_unemployed(f,n):
    c=Canvas();t=f/n
    # A job seeker examines vacancies while not currently holding a job.
    c.rect(6,6,68,68,'L');c.rect(12,15,19,20,'E');c.rect(12,15,19,6,'h');c.rect(9,35,25,28,'P');c.rect(6,63,68,10,'T');c.rect(37,13,34,47,'W');c.rect(37,13,34,7,'B');
    for i in range(4):c.rect(41,25+i*7,4,4,'N');c.rect(48,25+i*7,19,2,'D');c.rect(48,28+i*7,14,1,'N')
    y=28+round(21*t);line(c,[(32,40),(36,48),(42,y)],'E',4);c.rect(39,y-4,29,7,'Y');c.rect(41,y-2,5,3,'D');c.rect(49,y-2,15,2,'D');c.outline();return c

WORK_EMPLOYMENT={
 'candidate':(frame_candidate,'A prospective employee waits outside an interview room holding an application folder.'),
 'interview':(frame_interview,'An interviewer and an applicant exchange questions across a desk.'),
 'employ':(frame_employ,'A business representative welcomes a new worker with a workplace badge.'),
 'employee':(frame_employee,'An identified employee works at an assigned computer workstation.'),
 'employer':(frame_employer,'An employer distributes wage envelopes to two workers.'),
 'employment':(frame_employment,'A signed employment agreement connects a worker to a workplace.'),
 'hire':(frame_hire,'A recruiter selects an applicant from three candidate records.'),
 'unemployed':(frame_unemployed,'A job seeker without current employment examines available vacancies.'),
}
