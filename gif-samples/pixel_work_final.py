"""Individual illustrations for the remaining work vocabulary. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_profession(f,n):
    c=Canvas();t=f/n
    # Three distinct occupational identities, each with a characteristic tool.
    for i,(x,col,skin) in enumerate(((18,'W','E'),(40,'B','S'),(62,'G','E'))):
        c.rect(x-7,17,14,15,skin);c.rect(x-7,17,14,5,'H');c.rect(x-9,32,18,23,col);c.rect(x-7,55,6,16,'D');c.rect(x+2,55,6,16,'D')
    c.rect(12,10,12,8,'W');c.rect(17,11,3,6,'R');c.rect(15,13,7,2,'R');poly(c,[(31,19),(31,12),(35,8),(45,8),(49,12),(49,19)],'Y');c.rect(30,18,20,3,'O');c.rect(57,8,11,10,'W');c.rect(59,10,7,6,'N');c.rect(55,43,14,12,'T');c.rect(59,40,6,4,'H');c.rect(16,35,3,10,'R');c.rect(12,38,11,3,'R');c.rect(35,38,10,5,'Y');k=min(2,int(t*3));c.rect(9+k*22,73,18,3,'O');c.outline();return c


def frame_professional(f,n):
    c=Canvas();t=f/n
    # A professional consults a client using specialist instruments and a documented procedure.
    c.rect(6,7,68,66,'L');c.rect(10,12,18,19,'E');c.rect(10,12,18,6,'h');c.rect(7,31,24,27,'W');c.rect(17,31,4,22,'N');c.rect(23,36,5,7,'B');c.rect(57,14,14,15,'S');c.rect(57,14,14,5,'A');c.rect(54,29,20,24,'P');c.rect(6,57,68,16,'T');c.rect(33,34,19,21,'W');c.rect(36,38,13,2,'N');c.rect(36,44,13,2,'N');d=round(4*sin(t*2*pi));line(c,[(30,35),(36,43),(42+d,46)],'E',4);line(c,[(42+d,46),(48+d,33)],'D',2);line(c,[(55,33),(49,41),(48,49)],'S',4);c.rect(33,62,18,7,'N');c.rect(36,64,5,3,'B');c.outline();return c


def frame_qualified(f,n):
    c=Canvas();t=f/n
    # A worker's formal credential is checked and confirmed before performing a job.
    c.rect(13,11,23,21,'S');c.rect(13,11,23,6,'A');c.rect(9,32,31,26,'B');c.rect(13,58,9,14,'D');c.rect(27,58,9,14,'D');c.rect(44,8,28,40,'L');c.rect(48,12,20,32,'W');c.rect(51,16,14,3,'D');c.rect(51,23,14,2,'N');c.rect(51,28,10,2,'N');c.rect(58,34,7,7,'Y');line(c,[(38,35),(45,39),(48,35)],'S',4);c.rect(48,53,24,19,'G');k=round(10*t)
    if k>2:line(c,[(52,62),(57,67)],'W',3)
    if k>5:line(c,[(57,67),(67,57)],'W',3)
    c.outline();return c


def frame_resource(f,n):
    c=Canvas();t=f/n
    # Materials, tools and information are available to complete a practical project.
    c.rect(6,7,68,66,'H');c.rect(10,11,60,58,'L');c.rect(10,38,60,4,'T');c.rect(30,11,3,58,'T');c.rect(49,11,3,58,'T');c.rect(14,24,12,10,'N');c.rect(17,14,6,12,'B');c.rect(36,15,10,19,'P');c.rect(37,18,7,3,'W');c.rect(56,15,11,19,'G');c.rect(58,19,7,3,'W');c.rect(14,47,12,17,'T');c.rect(36,48,10,16,'N');line(c,[(58,63),(64,46)],'D',3);c.rect(59,45,9,5,'N');k=min(2,int(t*3));x=12+k*20;line(c,[(x,44),(x+15,44),(x+15,66),(x,66),(x,44)],'O',2);c.outline();return c


def frame_volunteer(f,n):
    c=Canvas();t=f/n
    # A community volunteer freely helps distribute donated supplies.
    c.rect(5,7,70,66,'L');c.rect(9,12,15,16,'E');c.rect(9,12,15,5,'h');c.rect(6,28,21,28,'G');c.rect(9,56,7,16,'D');c.rect(20,56,7,16,'D');poly(c,[(11,35),(15,32),(18,35),(21,32),(24,35),(24,39),(18,44),(11,39)],'R');c.rect(56,13,15,15,'S');c.rect(56,13,15,4,'A');c.rect(53,28,21,28,'P');c.rect(56,56,7,16,'D');c.rect(67,56,7,16,'D');u=min(1,t*1.35);x=29+round(15*u);c.rect(x,40,17,14,'T');c.rect(x+7,40,4,14,'L');line(c,[(25,32),(30,45),(x,46)],'E',4);line(c,[(54,32),(49,44),(x+16,46)],'S',4);c.rect(30,61,20,11,'T');c.rect(35,57,10,5,'Y');c.outline();return c

WORK_FINAL={
 'profession':(frame_profession,'Three people with distinctive occupational clothing and tools represent different professions.'),
 'professional':(frame_professional,'A professional provides a documented specialist service to a client.'),
 'qualified':(frame_qualified,'A worker holds a verified formal credential for their job.'),
 'resource':(frame_resource,'A supply cabinet contains materials, tools and information available for a project.'),
 'volunteer':(frame_volunteer,'A community volunteer distributes donated supplies to another person.'),
}
