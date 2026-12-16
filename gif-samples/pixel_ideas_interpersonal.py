"""Individually authored interpersonal concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_agreement(f,n):
    c=Canvas();t=f/n
    # Two participants accept the same written proposal.
    c.rect(23,9,34,32,'W');c.rect(23,9,34,6,'B');c.rect(29,20,22,3,'N');c.rect(29,27,17,2,'N');c.rect(29,33,20,2,'N')
    for x,skin,hair,col in ((15,'E','h','G'),(65,'S','A','P')):
        c.rect(x-8,43,17,17,skin);c.rect(x-8,43,17,5,hair);c.rect(x-11,60,23,13,col)
    u=min(1,t*1.35);d=round(11*u);line(c,[(25,63),(29,53),(29+d,47)],'E',4);line(c,[(55,63),(51,53),(51-d,47)],'S',4)
    if u>.85:line(c,[(32,31),(37,36),(49,24)],'G',3)
    c.outline();return c


def frame_argument(f,n):
    c=Canvas();t=f/n
    # Two people exchange opposing statements in a verbal disagreement.
    for x,skin,hair,col in ((18,'S','H','B'),(62,'E','h','P')):
        c.rect(x-9,38,19,21,skin);c.rect(x-9,38,19,6,hair);c.rect(x-12,59,25,14,col);c.rect(x-5,47,3,3,'D');c.rect(x+3,47,3,3,'D')
    k=int(t*4)%2
    c.rect(5,9,32,22,'W' if k==0 else 'N');poly(c,[(12,31),(24,31),(18,38)],'W' if k==0 else 'N');c.rect(43,9,32,22,'W' if k==1 else 'N');poly(c,[(55,31),(67,31),(62,38)],'W' if k==1 else 'N');line(c,[(12,18),(20,13),(28,18),(20,25),(12,18)],'B',2);line(c,[(50,13),(66,25)],'R',3);line(c,[(66,13),(50,25)],'R',3);d=round(3*sin(t*4*pi));line(c,[(30,63),(36,55),(36,47+d)],'S',4);line(c,[(50,63),(44,55),(44,47-d)],'E',4);c.outline();return c


def frame_complaint(f,n):
    c=Canvas();t=f/n
    # A customer points out a damaged purchase and communicates dissatisfaction.
    c.rect(7,40,66,8,'T');c.rect(9,8,19,19,'S');c.rect(9,8,19,5,'H');c.rect(6,27,25,13,'P');line(c,[(14,22),(19,19),(24,22)],'H',1);c.rect(52,8,19,19,'E');c.rect(52,8,19,5,'h');c.rect(49,27,25,13,'B');c.rect(32,26,17,14,'N');line(c,[(38,26),(35,31),(43,34),(39,40)],'D',2);d=round(3*sin(t*2*pi));line(c,[(29,31),(35,26+d),(40,28)],'S',4);c.rect(12,53,56,19,'W');c.rect(17,58,46,3,'N');c.rect(17,64,33,2,'N');c.rect(60,64,4,4,'R');c.outline();return c


def frame_request(f,n):
    c=Canvas();t=f/n
    # One person asks another for a glass of water before it is handed over.
    c.rect(8,37,19,20,'E');c.rect(8,37,19,5,'h');c.rect(5,57,25,16,'B');c.rect(53,37,19,20,'S');c.rect(53,37,19,5,'H');c.rect(50,57,25,16,'G');c.rect(7,7,36,23,'W');poly(c,[(13,30),(25,30),(18,37)],'W');poly(c,[(17,12),(30,12),(28,26),(19,26)],'C');c.rect(19,18,9,2,'W');d=round(3*sin(t*2*pi));line(c,[(29,61),(38,54),(42,49+d)],'E',4);c.rect(49,51,9,14,'C');c.rect(50,57,7,2,'W');line(c,[(54,61),(50,60)],'S',4);c.outline();return c


def frame_permission(f,n):
    c=Canvas();t=f/n
    # A person receives permission to pass a controlled entrance.
    c.rect(45,8,27,65,'T');c.rect(49,12,19,61,'L');c.rect(48,27,22,4,'N');c.rect(7,34,17,18,'S');c.rect(7,34,17,5,'H');c.rect(5,52,21,15,'P');c.rect(8,67,6,6,'D');c.rect(17,67,6,6,'D');c.rect(28,16,15,16,'E');c.rect(28,16,15,5,'h');c.rect(26,32,19,22,'B');c.rect(29,54,6,19,'D');c.rect(38,54,6,19,'D');u=min(1,t*1.35);d=round(8*u);c.rect(49,27-d,22,4,'G');c.rect(52,14,13,10,'W');
    if u>.6:line(c,[(54,18),(57,21),(63,15)],'G',2)
    line(c,[(26,38),(20,43),(24,47)],'E',3);c.outline();return c


def frame_favour(f,n):
    c=Canvas();t=f/n
    # A neighbour helps another by carrying one of their shopping bags.
    for x,skin,hair,col in ((19,'S','A','P'),(59,'E','h','B')):
        c.rect(x-8,9,17,19,skin);c.rect(x-8,9,17,5,hair);c.rect(x-11,28,23,27,col);c.rect(x-8,55,7,18,'D');c.rect(x+2,55,7,18,'D')
    u=min(1,t*1.35);x=33+round(17*u);c.rect(7,47,15,20,'T');line(c,[(10,47),(10,41),(18,41),(18,47)],'H',2);c.rect(x,47,15,20,'T');line(c,[(x+3,47),(x+3,41),(x+11,41),(x+11,47)],'H',2);line(c,[(29,33),(35,39),(x+3,41)],'S',3);line(c,[(49,33),(45,39),(x+10,41)],'E',3);c.outline();return c


def frame_respect(f,n):
    c=Canvas();t=f/n
    # One participant listens while the other speaks, then the roles reverse.
    for x,skin,hair,col in ((20,'E','h','B'),(60,'S','H','G')):
        c.rect(x-9,32,19,21,skin);c.rect(x-9,32,19,6,hair);c.rect(x-12,53,25,20,col);c.rect(x-5,42,3,3,'D');c.rect(x+3,42,3,3,'D')
    k=int(t*2)%2;x=7 if k==0 else 41;c.rect(x,7,32,18,'W');c.rect(x+5,12,22,2,'N');c.rect(x+5,17,15,2,'N');poly(c,[(x+8,25),(x+18,25),(x+13,32)],'W');c.rect(16 if k==0 else 56,48,8,3,'H');line(c,[(48 if k==0 else 32,61),(40,64)],'S' if k==0 else 'E',3);c.outline();return c


def frame_responsibility(f,n):
    c=Canvas();t=f/n
    # A person completes an assigned duty by caring for a plant.
    c.rect(7,8,29,25,'W');c.rect(7,8,29,6,'B');c.rect(12,19,19,2,'N');c.rect(12,25,15,2,'N');c.rect(12,40,19,18,'E');c.rect(12,40,19,5,'h');c.rect(9,58,25,15,'G');c.rect(48,59,24,7,'T');poly(c,[(51,66),(69,66),(65,73),(55,73)],'H');line(c,[(60,59),(60,35)],'g',3);poly(c,[(60,44),(49,34),(46,41),(60,50)],'G');poly(c,[(60,40),(70,29),(73,36),(60,46)],'G');d=round(4*sin(t*pi));c.rect(35,42-d,14,12,'B');line(c,[(49,45-d),(56,49-d)],'B',3);line(c,[(38,43-d),(33,39-d),(33,49-d),(38,51-d)],'B',2);line(c,[(33,61),(40,54),(39,49-d)],'E',3)
    for i in range(3):c.rect(56+i*2,50+round(8*((t+i*.2)%1)),2,3,'C')
    if t>.7:line(c,[(15,24),(19,28),(30,19)],'G',2)
    c.outline();return c

IDEAS_INTERPERSONAL={
 'agreement':(frame_agreement,'Two participants accept the same proposal.'),
 'argument':(frame_argument,'Two people exchange opposing statements in a verbal disagreement.'),
 'complaint':(frame_complaint,'A customer points out a damaged purchase.'),
 'request':(frame_request,'A person asks another for a glass of water.'),
 'permission':(frame_permission,'A person receives authorisation to enter.'),
 'favour':(frame_favour,'A neighbour helps carry another person’s shopping bag.'),
 'respect':(frame_respect,'Two participants listen to each other and take turns speaking.'),
 'responsibility':(frame_responsibility,'A person completes an assigned plant-care duty.'),
}
