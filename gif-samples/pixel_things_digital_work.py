"""Individual digital work and computing concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_file(f,n):
    c=Canvas();t=f/n
    poly(c,[(6,24),(29,24),(35,31),(73,31),(73,70),(6,70)],'y');c.rect(9,34,61,33,'Y')
    d=round(13*sin(t*pi));poly(c,[(25,23-d),(48,23-d),(59,34-d),(59,57-d),(25,57-d)],'W');poly(c,[(48,23-d),(48,34-d),(59,34-d)],'N');c.rect(30,38-d,22,3,'B');c.rect(30,45-d,17,2,'N');c.rect(30,50-d,22,2,'N')
    poly(c,[(6,43),(73,43),(67,70),(6,70)],'Y');c.rect(9,45,57,3,'L');c.outline();return c


def frame_attachment(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'D');c.rect(9,10,62,60,'W');c.rect(9,10,62,10,'B');c.rect(14,24,49,3,'N');c.rect(14,31,34,2,'N');c.rect(14,39,44,2,'N');c.rect(13,49,54,16,'L');c.rect(17,52,10,10,'B');c.rect(31,53,24,3,'D');c.rect(31,59,15,2,'N')
    d=round(3*sin(t*pi));line(c,[(62,58-d),(68,47-d),(68,40-d),(63,37-d),(58,40-d),(53,49-d),(55,53-d),(59,52-d),(64,44-d)],'D',3);c.outline();return c


def frame_password(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'D');c.rect(9,10,62,60,'W');c.rect(9,10,62,9,'B');line(c,[(29,37),(29,27),(34,22),(46,22),(51,27),(51,37)],'D',5);c.rect(25,34,30,17,'Y');c.rect(38,39,5,7,'H');c.rect(14,56,52,10,'N');c.rect(17,58,46,6,'L')
    for i in range(min(6,1+int(t*8))):
        x=21+i*7;line(c,[(x-2,59),(x+2,63)],'D',1);line(c,[(x+2,59),(x-2,63)],'D',1);line(c,[(x-2,61),(x+2,61)],'D',1)
    c.outline();return c


def frame_code(f,n):
    c=Canvas();t=f/n
    # Source code appears in an editor, using recognizable brackets and indentation.
    c.rect(5,6,70,68,'D');c.rect(8,9,64,62,'K');c.rect(8,9,64,8,'N');c.rect(12,21,6,46,'D')
    line(c,[(28,23),(21,30),(28,37)],'C',3);line(c,[(39,22),(32,38)],'Y',3);line(c,[(43,23),(50,30),(43,37)],'C',3)
    for x,y,w,col in ((22,44,13,'P'),(38,44,22,'G'),(28,50,20,'B'),(51,50,12,'Y'),(28,56,12,'G'),(43,56,19,'C'),(22,62,8,'P')):c.rect(x,y,w,2,col)
    if t<.5:c.rect(33,61,2,5,'W')
    c.outline();return c


def frame_data(f,n):
    c=Canvas();t=f/n
    # Structured rows of information feed a simple bar chart.
    c.rect(5,9,34,62,'N');c.rect(8,12,28,56,'W');c.rect(8,12,28,8,'B')
    for row in range(5):
        for col in range(2):c.rect(11+col*13,24+row*8,10,5,('C','G','Y','P','B')[row])
    c.rect(45,12,30,56,'L');line(c,[(49,18),(49,62),(71,62)],'D',2)
    for i,h in enumerate((16,30,22)):
        hh=max(1,round(h*min(1,t*1.6)));c.rect(52+i*7,60-hh,5,hh,('C','G','P')[i])
    c.outline();return c


def frame_software(f,n):
    c=Canvas();t=f/n
    # Several distinct application windows run on a single computer.
    c.rect(5,9,70,54,'D');c.rect(9,13,62,46,'B');c.rect(33,63,14,7,'N');c.rect(23,70,34,4,'D')
    for x,y,col in ((13,17,'G'),(37,21,'P'),(25,36,'O')):
        c.rect(x,y,28,20,'N');c.rect(x+2,y+2,24,16,'W');c.rect(x+2,y+2,24,5,col);c.rect(x+5,y+10,8,6,'C');c.rect(x+16,y+11,8,2,'D');c.rect(x+16,y+15,6,2,'D')
    d=round(3*sin(t*pi));poly(c,[(53+d,42),(53+d,55),(57+d,51),(62+d,56),(65+d,53),(60+d,48),(65+d,46)],'D');c.outline();return c


def frame_robot(f,n):
    c=Canvas();t=f/n
    c.rect(38,5,4,8,'D');c.rect(35,3,10,5,'R');poly(c,[(22,13),(58,13),(64,19),(64,40),(58,46),(22,46),(16,40),(16,19)],'N');c.rect(21,19,38,21,'D');c.rect(26,24,8,7,'C');c.rect(46,24,8,7,'C');c.rect(31,34,18,3,'W');c.rect(36,46,8,5,'D');c.rect(23,51,34,17,'B');c.rect(31,55,18,8,'N');c.rect(34,57,3,4,'G');c.rect(41,57,5,4,'Y');c.rect(25,68,10,8,'D');c.rect(45,68,10,8,'D')
    d=round(5*sin(t*2*pi));line(c,[(23,54),(13,58),(8,47+d)],'N',6);line(c,[(57,54),(67,58),(72,47-d)],'N',6);line(c,[(5,47+d),(8,42+d),(12,47+d)],'D',3);line(c,[(68,47-d),(72,42-d),(76,47-d)],'D',3);c.outline();return c


def frame_ai(f,n):
    c=Canvas();t=f/n
    # A circuit-based processor receives input and produces a learned classification.
    c.rect(19,15,42,42,'D');c.rect(23,19,34,34,'P')
    for i in range(5):
        q=24+i*7;c.rect(q,9,3,6,'N');c.rect(q,57,3,6,'N');c.rect(13,q-5,6,3,'N');c.rect(61,q-5,6,3,'N')
    nodes=[(30,26),(30,45),(40,22),(40,36),(40,49),(50,28),(50,44)]
    edges=[(0,2),(0,3),(1,3),(1,4),(2,5),(3,5),(3,6),(4,6)]
    for a,b in edges:line(c,[nodes[a],nodes[b]],'C',1)
    for i,(x,y) in enumerate(nodes):c.rect(x-2,y-2,5,5,'Y' if i==int(t*7)%7 else 'W')
    c.rect(5,66,23,8,'N');c.rect(9,68,15,3,'B');line(c,[(29,70),(51,70)],'G',2);poly(c,[(47,66),(54,70),(47,74)],'G');c.rect(57,65,17,11,'G');line(c,[(60,70),(63,73),(71,67)],'W',2);c.outline();return c

DIGITAL_WORK={
 'file':(frame_file,'A digital document is revealed within a file folder.'),
 'attachment':(frame_attachment,'An electronic message contains an attached file identified by a paperclip.'),
 'password':(frame_password,'A locked login form gradually fills with masked password characters.'),
 'code':(frame_code,'A source-code editor displays colored syntax, brackets and indentation.'),
 'data':(frame_data,'Structured rows of information are represented in a corresponding bar chart.'),
 'software':(frame_software,'Multiple running application windows represent computer software rather than hardware.'),
 'robot':(frame_robot,'A mechanical humanoid robot has articulated arms, electronic eyes and a control panel.'),
 'ai':(frame_ai,'An electronic neural-network processor activates interconnected nodes and produces an output classification.'),
}
