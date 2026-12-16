"""Individually authored cognition and mental-process concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_mind(f,n):
    c=Canvas();t=f/n
    # A head contains several connected mental representations.
    poly(c,[(18,66),(18,48),(10,32),(13,19),(23,9),(43,7),(58,17),(63,31),(70,41),(62,46),(62,59),(49,63),(49,73),(18,73)],'S');poly(c,[(18,21),(27,13),(43,13),(54,22),(55,37),(43,45),(27,42),(18,32)],'P');nodes=[(26,23),(44,22),(36,33),(25,36),(47,36)];edges=[(0,1),(0,2),(1,2),(2,3),(2,4)];k=int(t*5)%5
    for a,b in edges:line(c,[nodes[a],nodes[b]],'W',1)
    for i,(x,y) in enumerate(nodes):c.rect(x-3,y-3,7,7,'Y' if i==k else 'M')
    c.rect(53,45,5,3,'D');c.outline();return c


def frame_thinking(f,n):
    c=Canvas();t=f/n
    # A person works through successive stages of a small puzzle mentally.
    c.rect(10,38,25,24,'E');c.rect(10,38,25,7,'h');c.rect(16,49,3,3,'D');c.rect(27,49,3,3,'D');c.rect(7,62,31,11,'B');line(c,[(34,65),(43,60),(29,56)],'E',4);c.rect(36,7,38,34,'W');c.rect(37,44,6,6,'W');c.rect(30,52,4,4,'W');c.rect(42,14,10,10,'G');c.rect(58,14,10,10,'Y');c.rect(42,27,10,10,'B');c.rect(58,27,10,10,'N');u=min(1,t*1.35);x=58+round(10*(1-u));y=27-round(15*(1-u));c.rect(x,y,9,9,'P');c.outline();return c


def frame_thought(f,n):
    c=Canvas();t=f/n
    # One particular mental image appears above a person's head.
    c.rect(12,40,25,23,'S');c.rect(12,40,25,7,'H');c.rect(18,50,3,3,'D');c.rect(29,50,3,3,'D');c.rect(9,63,31,10,'G');c.rect(35,7,38,32,'W');c.rect(35,43,6,6,'W');c.rect(30,51,4,4,'W');c.rect(43,22,22,13,'T');poly(c,[(40,22),(54,12),(68,22)],'R');c.rect(51,27,7,8,'H');d=round(2*sin(t*2*pi));line(c,[(68,9+d),(68,15+d)],'Y',2);line(c,[(65,12+d),(71,12+d)],'Y',2);c.outline();return c


def frame_memory(f,n):
    c=Canvas();t=f/n
    # A photograph is mentally recalled by the same person later.
    c.rect(7,8,30,31,'H');c.rect(10,11,24,25,'W');c.rect(13,15,18,17,'C');poly(c,[(14,30),(19,22),(24,27),(30,19),(30,30)],'G');c.rect(25,16,4,4,'Y');c.rect(45,40,23,23,'E');c.rect(45,40,23,6,'h');c.rect(50,50,3,3,'D');c.rect(61,50,3,3,'D');c.rect(42,63,29,10,'P');u=min(1,t*1.35);w=round(29*u);c.rect(43,7,w,28,'W')
    if u>.65:
        c.rect(47,11,21,19,'C');poly(c,[(48,28),(53,20),(58,25),(66,17),(66,28)],'G');c.rect(61,13,4,4,'Y');c.rect(48,37,5,5,'W')
    line(c,[(38,19),(42,19)],'O',2);c.outline();return c


def frame_belief(f,n):
    c=Canvas();t=f/n
    # A person holds a conviction about a future seedling before it is visible.
    c.rect(10,37,24,24,'S');c.rect(10,37,24,7,'A');c.rect(15,48,3,3,'D');c.rect(26,48,3,3,'D');c.rect(7,61,30,12,'B');c.rect(45,57,27,7,'T');poly(c,[(48,64),(69,64),(65,73),(52,73)],'H');c.rect(52,54,13,3,'T');c.rect(36,7,38,33,'W');c.rect(36,43,6,6,'W');c.rect(30,51,4,4,'W');c.rect(45,30,21,5,'T');line(c,[(55,30),(55,17)],'G',2);poly(c,[(55,24),(45,15),(44,21),(55,27)],'G');poly(c,[(55,21),(65,12),(67,18),(55,25)],'G');d=round(3*sin(t*2*pi));line(c,[(35,60),(41,55),(50,56+d)],'S',4);c.outline();return c


def frame_doubt(f,n):
    c=Canvas();t=f/n
    # Uncertainty is conveyed by a hesitant person and two unresolved answers.
    c.rect(27,37,26,25,'E');c.rect(27,37,26,7,'h');line(c,[(32,46),(36,44)],'D',2);line(c,[(44,44),(48,46)],'D',2);c.rect(36,55,8,2,'H');c.rect(23,62,34,11,'P');c.rect(7,9,26,23,'W');c.rect(47,9,26,23,'W');c.rect(14,15,12,11,'B');c.rect(54,15,12,11,'R');d=round(3*sin(t*2*pi));line(c,[(34,16+d),(37,10+d),(44,10+d),(47,15+d),(40,22+d),(40,25+d)],'D',3);c.rect(39,29+d,3,3,'D');c.outline();return c


def frame_attention(f,n):
    c=Canvas();t=f/n
    # A learner focuses on one object while other stimuli remain in the background.
    c.rect(6,7,68,66,'L');c.rect(12,34,24,24,'E');c.rect(12,34,24,7,'h');c.rect(28,45,4,4,'D');c.rect(8,58,32,15,'G');c.rect(51,11,18,13,'N');c.rect(51,55,18,13,'N');c.rect(51,29,18,18,'Y');c.rect(57,35,6,6,'R');d=round(3*sin(t*2*pi));line(c,[(35,46),(47,38+d)],'B',2);line(c,[(48,26),(48,22),(72,22),(72,26)],'O',2);line(c,[(48,50),(48,54),(72,54),(72,50)],'O',2);c.outline();return c


def frame_interest(f,n):
    c=Canvas();t=f/n
    # A curious reader leans towards an open illustrated book.
    d=round(3*sin(t*pi));c.rect(26,8+d,28,25,'S');c.rect(26,8+d,28,7,'H');c.rect(32,19+d,4,4,'D');c.rect(44,19+d,4,4,'D');line(c,[(35,27+d),(40,30+d),(45,27+d)],'H',2);c.rect(22,33+d,36,22,'B');poly(c,[(8,43),(24,39),(40,44),(56,39),(72,43),(72,69),(56,65),(40,70),(24,65),(8,69)],'W');line(c,[(40,44),(40,70)],'H',1);c.rect(13,48,21,3,'N');c.rect(13,55,17,2,'N');c.rect(45,47,21,16,'C');poly(c,[(47,61),(53,52),(58,57),(64,49),(64,61)],'G');line(c,[(23,38+d),(17,43),(15,52)],'S',4);line(c,[(57,38+d),(65,43),(67,52)],'S',4);c.outline();return c

IDEAS_THINKING={
 'mind':(frame_mind,'Connected mental representations are shown inside a head.'),
 'thinking':(frame_thinking,'A person mentally works through a puzzle.'),
 'thought':(frame_thought,'A single mental image appears in a thought bubble.'),
 'memory':(frame_memory,'An earlier visual experience is recalled mentally.'),
 'belief':(frame_belief,'A person holds a conviction about a future seedling.'),
 'doubt':(frame_doubt,'A person hesitates between unresolved possibilities.'),
 'attention':(frame_attention,'A learner focuses on one stimulus among several.'),
 'interest':(frame_interest,'A reader leans towards a book with curiosity.'),
}
