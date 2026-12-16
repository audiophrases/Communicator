"""Individually authored workplace organisation illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_conference(f,n):
    c=Canvas();t=f/n
    # A conference speaker presents to rows of delegates in a meeting hall.
    c.rect(5,5,70,69,'L');c.rect(25,8,45,28,'W');c.rect(29,12,37,5,'B');line(c,[(31,31),(40,23),(48,27),(61,19)],'G',2);c.rect(13,15,12,12,'E');c.rect(13,15,12,4,'h');c.rect(10,27,18,17,'D');c.rect(7,35,23,10,'T');d=round(4*sin(t*2*pi));line(c,[(26,29),(32,24),(36+d,21)],'E',3);c.rect(5,45,70,4,'H')
    for j in range(2):
        for i in range(4):
            x=13+i*18;y=52+j*11;c.rect(x-4,y,9,7,'S' if (i+j)%2 else 'E');c.rect(x-4,y,9,2,'H');c.rect(x-6,y+7,13,4,('B','G','P','R')[i])
    c.outline();return c


def frame_department(f,n):
    c=Canvas();t=f/n
    # A building cutaway isolates one functional department among three workplace divisions.
    c.rect(6,7,68,66,'N');c.rect(10,11,60,58,'L');c.rect(10,28,60,4,'D');c.rect(10,48,60,4,'D')
    c.rect(14,15,15,10,'B');c.rect(16,17,11,6,'C');c.rect(34,20,29,5,'T');c.rect(14,36,14,9,'G');c.rect(34,36,12,9,'W');c.rect(50,36,14,9,'P');c.rect(14,56,18,10,'T');c.rect(36,56,28,10,'N');c.rect(42,58,16,6,'C');d=round(2*sin(t*2*pi));line(c,[(8,32),(5+d,32),(5+d,47),(8,47)],'O',2);line(c,[(72,32),(75-d,32),(75-d,47),(72,47)],'O',2);c.outline();return c


def frame_manage(f,n):
    c=Canvas();t=f/n
    # A person actively reallocates tasks and resources between workstations.
    c.rect(30,8,20,18,'E');c.rect(30,8,20,5,'h');c.rect(27,26,26,22,'B');u=min(1,t*1.35);x=18+round(44*u);c.rect(5,52,30,20,'T');c.rect(45,52,30,20,'T');c.rect(9,56,9,12,'G');c.rect(22,56,9,12,'P');c.rect(49,56,9,12,'B');c.rect(x-6,43,12,9,'Y');line(c,[(28,30),(25,40),(x-6,44)],'E',4);line(c,[(52,30),(57,39),(x+6,44)],'E',4);c.outline();return c


def frame_management(f,n):
    c=Canvas();t=f/n
    # An organisational chart links coordination to three operational teams.
    c.rect(28,6,24,17,'B');c.rect(36,9,8,7,'S');c.rect(33,16,14,5,'D');line(c,[(40,23),(40,34),(14,34),(14,43)],'N',2);line(c,[(40,34),(40,43)],'N',2);line(c,[(40,34),(66,34),(66,43)],'N',2)
    for i,x in enumerate((5,31,57)):
        c.rect(x,43,18,28,('G','P','O')[i]);c.rect(x+3,47,5,7,'S');c.rect(x+10,47,5,7,'E');c.rect(x+2,54,7,12,'B');c.rect(x+9,54,7,12,'D')
    k=min(2,int(t*3));x=(14,40,66)[k];line(c,[(40,25),(40,34),(x,34),(x,41)],'Y',3);c.outline();return c


def frame_organiser(f,n):
    c=Canvas();t=f/n
    # An event organiser coordinates seating, invitations and a venue layout.
    c.rect(7,9,17,17,'S');c.rect(7,9,17,5,'A');c.rect(5,26,22,29,'P');c.rect(8,55,7,17,'D');c.rect(19,55,7,17,'D');c.rect(32,7,42,38,'W');c.rect(36,11,34,7,'B')
    for y in (22,32):
        for x in (37,48,59):c.rect(x,y,7,6,'N')
    k=min(5,int(t*6));x=37+(k%3)*11;y=22+(k//3)*10;c.rect(x,y,7,6,'G');line(c,[(25,30),(32,37),(x,y+3)],'S',4);c.rect(37,52,33,19,'Y');line(c,[(37,52),(53,61),(70,52)],'O',2);c.outline();return c


def frame_planning(f,n):
    c=Canvas();t=f/n
    # Tasks are placed on a chronological project plan before work begins.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,8,'B')
    for i in range(5):c.rect(29+i*9,19,1,50,'N')
    for i in range(4):
        y=23+i*12;c.rect(10,y,14,3,'D');c.rect(10,y+5,10,2,'N');c.rect(28,y+9,43,1,'N')
        if t>.08+i*.18:c.rect(30+i*7,y,22-i*3,6,('B','G','P','O')[i])
    c.outline();return c


def frame_task(f,n):
    c=Canvas();t=f/n
    # One assigned task is selected and completed on a checklist.
    c.rect(13,10,54,63,'T');c.rect(17,15,46,54,'W');c.rect(29,6,22,11,'D')
    for i in range(3):
        y=23+i*15;c.rect(22,y,9,9,'N');c.rect(35,y+2,22,3,'D')
    c.rect(20,37,39,13,'Y');c.rect(22,39,9,9,'W');c.rect(35,41,22,3,'D');u=min(1,t*1.4)
    if u>.2:line(c,[(23,42),(26,45)],'G',3)
    if u>.55:line(c,[(26,45),(33,36)],'G',3)
    c.outline();return c

WORK_ORGANISATION={
 'conference':(frame_conference,'A speaker presents information to rows of conference delegates.'),
 'department':(frame_department,'One functional division is highlighted within a workplace building cutaway.'),
 'manage':(frame_manage,'A person actively reallocates tasks and resources between workstations.'),
 'management':(frame_management,'A coordination structure connects management with three operational teams.'),
 'organiser':(frame_organiser,'An event organiser coordinates a seating plan and invitations.'),
 'planning':(frame_planning,'Tasks are progressively scheduled on a project timeline.'),
 'task':(frame_task,'One assigned item on a checklist is selected and completed.'),
}
