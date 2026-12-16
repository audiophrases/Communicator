"""Individually authored workplace roles and responsibilities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_manager(f,n):
    c=Canvas();t=f/n
    # A manager coordinates a team using a shared assignment board.
    c.rect(6,7,68,31,'W');c.rect(6,7,68,5,'B');c.rect(29,12,2,26,'N');c.rect(51,12,2,26,'N')
    for i,(x,y) in enumerate(((12,17),(34,21),(56,16))):c.rect(x,y,13,9,('G','Y','P')[i])
    c.rect(31,39,14,14,'E');c.rect(31,39,14,4,'h');c.rect(28,53,20,20,'D');c.rect(36,53,5,12,'W');d=round(8*sin(t*2*pi));line(c,[(46,56),(54,45),(56+d,28)],'E',4)
    for x,col in ((13,'B'),(66,'G')):c.rect(x-5,49,11,11,'S');c.rect(x-5,49,11,3,'H');c.rect(x-8,60,17,13,col)
    c.outline();return c


def frame_director(f,n):
    c=Canvas();t=f/n
    # A film director guides a scene while seated beside a recording camera.
    c.rect(7,7,66,65,'L');c.rect(7,62,66,10,'T');c.rect(13,15,15,16,'S');c.rect(13,15,15,5,'A');c.rect(10,31,21,21,'P');line(c,[(15,51),(9,60),(19,64)],'D',5);line(c,[(25,51),(35,57),(32,64)],'D',5);c.rect(8,51,25,4,'H');line(c,[(11,55),(28,71)],'H',3);line(c,[(29,55),(11,71)],'H',3);d=round(4*sin(t*2*pi));line(c,[(29,34),(38,29),(43,20+d)],'S',4);poly(c,[(40,17+d),(49,13+d),(49,26+d),(40,22+d)],'N');c.rect(53,34,18,14,'D');c.rect(46,37,8,8,'N');c.rect(56,29,9,5,'D');line(c,[(61,48),(53,70)],'D',3);line(c,[(61,48),(70,70)],'D',3);c.outline();return c


def frame_secretary(f,n):
    c=Canvas();t=f/n
    # An administrative secretary answers a telephone while updating an appointment schedule.
    c.rect(8,10,19,19,'E');c.rect(8,10,19,6,'H');c.rect(6,29,25,23,'P');c.rect(5,52,70,21,'T');c.rect(33,34,37,28,'W');c.rect(33,34,37,6,'B')
    for i in range(3):
        c.rect(37,44+i*5,29,1,'N');c.rect(45+i*7,41,1,18,'N')
    d=round(4*sin(t*2*pi));line(c,[(29,34),(37,44),(44+d,50)],'E',4);line(c,[(44+d,53),(48+d,44)],'D',2);line(c,[(8,35),(5,26),(10,22)],'E',4);line(c,[(8,17),(5,19),(5,28),(10,30)],'D',4);line(c,[(5,29),(7,40),(14,51)],'D',1);c.outline();return c


def frame_assistant(f,n):
    c=Canvas();t=f/n
    # An assistant hands a requested folder to a colleague at a desk.
    c.rect(7,12,16,16,'S');c.rect(7,12,16,5,'A');c.rect(5,28,21,27,'G');c.rect(8,55,7,17,'D');c.rect(19,55,7,17,'D');c.rect(56,12,16,16,'E');c.rect(56,12,16,5,'h');c.rect(53,28,23,27,'B');c.rect(57,55,7,17,'D');c.rect(67,55,7,17,'D');c.rect(31,52,20,20,'T');c.rect(28,49,26,4,'H');u=min(1,t*1.35);x=28+round(17*u);c.rect(x,34,17,13,'Y');c.rect(x+2,31,8,4,'O');line(c,[(24,31),(30,40),(x,40)],'S',4);line(c,[(54,32),(48,42),(x+15,42)],'E',4);c.outline();return c


def frame_assist(f,n):
    c=Canvas();t=f/n
    # One coworker supports another in lifting a large package.
    c.rect(5,70,70,4,'N');u=min(1,t*1.35);y=44-round(13*u)
    for x,col,skin,hair in ((15,'B','S','H'),(65,'G','E','h')):
        c.rect(x-6,13,13,14,skin);c.rect(x-6,13,13,4,hair);c.rect(x-9,27,19,24,col);c.rect(x-6,51,6,19,'D');c.rect(x+2,51,6,19,'D')
    c.rect(28,y,24,24,'T');c.rect(37,y,6,24,'L');line(c,[(24,32),(25,y+15),(30,y+20)],'S',4);line(c,[(56,32),(55,y+15),(50,y+20)],'E',4);c.outline();return c


def frame_staff(f,n):
    c=Canvas();t=f/n
    # A diverse group of workers shares matching workplace identification badges.
    for i,(x,y,col,skin,hair) in enumerate(((19,12,'B','E','h'),(40,8,'G','S','A'),(61,12,'P','S','H'),(27,40,'G','E','H'),(53,40,'B','S','h'))):
        c.rect(x-6,y,13,14,skin);c.rect(x-6,y,13,4,hair);c.rect(x-9,y+14,19,20,col);c.rect(x+2,y+18,5,6,'W');c.rect(x+3,y+19,3,2,'N')
    k=min(4,int(t*5));x,y=((19,12),(40,8),(61,12),(27,40),(53,40))[k];c.rect(x+2,y+18,5,2,'Y');c.outline();return c


def frame_uniform(f,n):
    c=Canvas();t=f/n
    # A coordinated work uniform comprises a matching shirt, trousers and identification badge.
    poly(c,[(8,19),(22,9),(31,15),(40,9),(54,19),(48,34),(41,29),(41,49),(21,49),(21,29),(14,34)],'B');poly(c,[(22,9),(31,15),(40,9),(36,24),(31,20),(26,24)],'C');c.rect(30,21,3,27,'D');c.rect(34,28,6,8,'W');c.rect(35,29,4,2,'N');poly(c,[(49,36),(71,36),(73,72),(63,72),(60,50),(57,72),(47,72)],'D');c.rect(49,36,22,5,'B');d=round(3*sin(t*2*pi));line(c,[(28,56+d),(33,61+d),(42,52+d)],'G',3);c.outline();return c


def frame_businessman(f,n):
    c=Canvas();t=f/n
    # A businessman carries a briefcase while reviewing a commercial chart.
    c.rect(14,9,19,20,'E');c.rect(14,9,19,6,'h');c.rect(18,18,3,2,'D');c.rect(27,18,3,2,'D');poly(c,[(12,29),(35,29),(41,55),(6,55)],'D');poly(c,[(19,29),(28,29),(24,49)],'W');poly(c,[(23,31),(26,31),(27,44),(24,48),(21,44)],'R');c.rect(13,55,9,17,'N');c.rect(27,55,9,17,'N');c.rect(45,8,28,29,'W');line(c,[(49,12),(49,32),(69,32)],'D',1);line(c,[(50,27),(55,23),(59,26),(66,15)],'G',2);d=round(2*sin(t*2*pi));line(c,[(37,34),(43,43),(48,48+d)],'E',4);c.rect(40,50+d,26,19,'H');c.rect(47,45+d,12,5,'H');c.rect(50,46+d,6,4,'L');c.rect(40,50+d,26,7,'T');c.rect(51,56+d,5,5,'Y');c.outline();return c

WORK_STAFF={
 'manager':(frame_manager,'A manager allocates assignments to a workplace team using a shared board.'),
 'director':(frame_director,'A film director directs a scene beside a recording camera.'),
 'secretary':(frame_secretary,'An administrative secretary answers a telephone and updates an appointment schedule.'),
 'assistant':(frame_assistant,'An assistant hands a requested folder to a colleague.'),
 'assist':(frame_assist,'Two coworkers cooperate to lift a package.'),
 'staff':(frame_staff,'A group of employees wears workplace identification badges.'),
 'uniform':(frame_uniform,'A matching work shirt and trousers form a workplace uniform.'),
 'businessman':(frame_businessman,'A businessman carries a briefcase and reviews a commercial chart.'),
}
