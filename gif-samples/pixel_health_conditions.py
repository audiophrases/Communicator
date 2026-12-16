"""Individual health-condition scenes. Visual verification intentionally deferred."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ill(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,38,7,shirt='P',shirt_sh='p',hair='H',expr='neutral')
    line(c,[(20,28),(27,31),(32,28)],'K',2)
    line(c,[(44,28),(51,31),(56,28)],'K',2)
    line(c,[(30,44),(38,40),(46,44)],'K',2)
    c.rect(23,18,29,8,'W');c.rect(25,20,25,4,'C')
    d=round(2*sin(t*4*pi))
    line(c,[(8,20+d),(5,26+d),(9,31+d)],'C',2)
    line(c,[(66,21-d),(70,27-d),(66,33-d)],'C',2)
    poly(c,[(7,65),(18,56),(34,58),(51,55),(69,64),(73,75),(7,75)],'B')
    c.rect(23,65,35,3,'b');c.outline();return c


def frame_illness(f,n):
    t=f/n;c=Canvas()
    # Medical file showing a person's symptoms over several days.
    c.rect(9,12,62,62,'W');c.rect(9,12,62,12,'B');c.rect(16,6,6,14,'D');c.rect(57,6,6,14,'D')
    poly(c,[(15,37),(19,29),(30,28),(36,35),(36,45),(29,52),(20,51),(14,44)],'S')
    c.rect(18,33,5,4,'K');c.rect(28,33,5,4,'K');line(c,[(20,45),(25,42),(31,45)],'K',2)
    c.rect(42,30,7,22,'N');c.rect(44,34,3,15,'R');c.rect(40,47,11,10,'R')
    for i in range(5):
        c.rect(15+i*11,61,8,7,'N')
        if i<=int(t*5):c.rect(16+i*11,62,6,5,'R')
    c.outline();return c


def frame_disease(f,n):
    t=f/n;c=Canvas()
    # Magnified tissue showing an expanding abnormal area among healthy cells.
    for y in (17,35,53):
        for x in (15,33,51):
            poly(c,[(x-7,y-5),(x-2,y-8),(x+5,y-7),(x+8,y),(x+5,y+7),(x-4,y+7),(x-8,y)],'S')
            c.rect(x-2,y-2,5,5,'M')
    d=round(3*sin(t*2*pi))
    poly(c,[(32,25),(43,22-d),(54,26),(61,35),(57+d,45),(46,51+d),(33,46),(26,36)],'r')
    for x,y in [(38,32),(48,29),(51,40),(39,42)]:c.rect(x,y,5,5,'P')
    line(c,[(59,48),(73,66)],'D',7)
    points=[(43+round(21*cos(i*pi/12)),35+round(21*sin(i*pi/12))) for i in range(25)]
    line(c,points,'B',3);c.outline();return c


def frame_symptom(f,n):
    t=f/n;c=Canvas()
    # Individual signs presented as three diagnostic observations.
    draw_portrait(c,26,10,shirt='G',shirt_sh='g',hair='h',expr='neutral')
    c.rect(13,31,5,5,'M');c.rect(34,31,5,5,'M')
    c.rect(48,7,25,66,'W')
    c.rect(53,12,5,15,'N');c.rect(55,16,2,11,'R');c.rect(51,24,9,7,'R')
    line(c,[(63,21),(66,24),(70,17)],'G',2)
    for x,y in [(55,39),(59,42),(54,46)]:c.rect(x,y,3,3,'R')
    line(c,[(63,42),(66,45),(70,38)],'G',2)
    line(c,[(53,59),(58,54),(61,59)],'P',3)
    if t>.35:line(c,[(63,61),(66,64),(70,57)],'G',2)
    c.outline();return c


def frame_stress(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,40,19,shirt='B',shirt_sh='b',hair='A',expr='neutral')
    line(c,[(22,38),(30,42)],'K',3);line(c,[(58,38),(50,42)],'K',3)
    line(c,[(31,53),(40,49),(49,53)],'K',2)
    # Hands press against the temples, while deadlines accumulate above.
    poly(c,[(8,62),(7,43),(12,34),(17,35),(20,47),(21,65)],'S')
    poly(c,[(72,62),(73,43),(68,34),(63,35),(60,47),(59,65)],'S')
    c.rect(7,5,19,15,'W');c.rect(9,6,15,4,'R')
    for x in (12,18):c.rect(x,13,3,3,'D')
    c.rect(31,3,18,16,'W');c.rect(34,6,12,2,'D');c.rect(34,11,12,2,'D')
    c.rect(56,5,16,16,'Y');line(c,[(64,8),(64,14),(69,14)],'K',2)
    d=round(2*sin(t*4*pi));line(c,[(3,24+d),(8,29+d),(3,34+d)],'R',2);line(c,[(76,24-d),(72,29-d),(76,34-d)],'R',2)
    c.outline();return c


def frame_suffer(f,n):
    t=f/n;c=Canvas()
    # Person bent forward, holding abdomen during recurring discomfort.
    poly(c,[(26,10),(43,8),(53,18),(52,33),(42,39),(28,35),(22,25)],'E')
    poly(c,[(22,25),(23,13),(31,7),(45,8),(53,18),(45,19),(38,14),(29,17)],'h')
    line(c,[(29,24),(35,27),(40,24)],'K',2);line(c,[(36,33),(42,31),(47,35)],'K',2)
    poly(c,[(27,38),(41,38),(54,51),(58,69),(21,72),(17,56)],'P')
    poly(c,[(22,43),(27,46),(30,58),(44,57),(48,61),(43,66),(25,66),(19,54)],'E')
    poly(c,[(48,44),(53,49),(49,59),(35,60),(31,55),(43,53)],'E')
    d=round(3*sin(t*4*pi));poly(c,[(63,44+d),(69,39+d),(67,49+d),(75,49+d),(63,62+d),(65,53+d),(58,52+d)],'Y')
    c.outline();return c


def frame_breathing(f,n):
    t=f/n;c=Canvas();d=round(4*sin(t*2*pi))
    # Lung lobes expand and contract around branching bronchi.
    c.rect(36,5,8,22,'N');c.rect(38,5,4,22,'W')
    poly(c,[(33,23),(24,17),(15-d,24),(9-d,38),(8-d,57),(15-d,69),(29,70),(36,61),(36,31)],'M')
    poly(c,[(47,23),(56,17),(65+d,24),(71+d,38),(72+d,57),(65+d,69),(51,70),(44,61),(44,31)],'M')
    line(c,[(40,17),(40,29),(25,40),(18-d,48)],'m',4);line(c,[(40,29),(55,40),(62+d,48)],'m',4)
    line(c,[(25,40),(25,57),(19-d,61)],'m',3);line(c,[(55,40),(55,57),(61+d,61)],'m',3)
    c.outline();return c

HEALTH_CONDITIONS={
 'ill':(frame_ill,'An unwell person with a cooling cloth, shivering beneath a blanket.'),
 'illness':(frame_illness,'A medical record showing fever and symptoms continuing across several days.'),
 'disease':(frame_disease,'A magnified abnormal region develops among healthy tissue cells.'),
 'symptom':(frame_symptom,'A person and a diagnostic checklist of specific signs of illness.'),
 'stress':(frame_stress,'An anxious person holds their temples beneath competing deadlines and tasks.'),
 'suffer':(frame_suffer,'A distressed person bends forward and holds their aching abdomen.'),
 'breathing':(frame_breathing,'An anatomical pair of lungs expands and contracts during respiration.'),
}
