"""Individually drawn mental actions and memory concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_imagine(f,n):
    c=Canvas();t=f/n
    c.rect(8,41,26,24,'S');c.rect(8,41,26,6,'A');c.rect(14,51,4,3,'K');c.rect(25,51,4,3,'K');line(c,[(15,59),(21,62),(27,59)],'K',1);c.rect(5,65,32,10,'P');c.rect(30,34,6,6,'N');c.rect(35,26,8,7,'N');poly(c,[(36,15),(42,6),(62,5),(73,11),(76,24),(69,36),(48,37),(37,29)],'W')
    d=round(3*sin(t*2*pi));poly(c,[(46,23+d),(52,15+d),(58,17+d),(64,12+d),(70,20+d),(63,29+d),(48,29+d)],'P');poly(c,[(55,22+d),(60,10+d),(64,22+d)],'Y');c.rect(52,25+d,6,4,'M');c.outline();return c


def frame_dream(f,n):
    c=Canvas();t=f/n
    # A sleeping person experiences a dream of flying among stars.
    c.rect(5,53,70,19,'B');c.rect(8,49,26,19,'W');c.rect(11,51,20,16,'E');c.rect(11,51,20,4,'h');line(c,[(15,58),(19,58)],'K',2);line(c,[(23,58),(27,58)],'K',2);c.rect(32,57,40,15,'P');c.rect(30,57,5,15,'M');c.rect(25,40,5,5,'N');c.rect(30,33,7,6,'N');poly(c,[(31,13),(38,5),(64,5),(74,13),(75,31),(67,38),(43,38),(32,30)],'D')
    d=round(4*sin(t*2*pi));poly(c,[(39,23+d),(48,16+d),(56,22+d),(65,16+d),(71,22+d),(57,29+d),(48,28+d)],'C');c.rect(52,20+d,5,4,'W');c.rect(39,10,3,3,'Y');c.rect(65,30,3,3,'Y');c.outline();return c


def frame_forget(f,n):
    c=Canvas();t=f/n
    c.rect(8,38,27,25,'S');c.rect(8,38,27,6,'H');c.rect(14,48,4,3,'K');c.rect(26,48,4,3,'K');line(c,[(15,58),(21,55),(28,58)],'K',1);c.rect(5,63,33,12,'G');c.rect(32,31,5,5,'N');c.rect(38,24,7,6,'N');poly(c,[(40,9),(49,5),(68,5),(75,12),(75,30),(68,36),(49,36),(40,30)],'W')
    if t<.45:
        c.rect(47,15,12,12,'Y');c.rect(50,18,6,6,'W');c.rect(58,19,12,4,'Y');c.rect(64,22,4,5,'Y')
    else:
        line(c,[(51,15),(55,11),(64,11),(69,16),(69,21),(60,27)],'N',3);c.rect(58,30,4,3,'N')
    c.outline();return c


def frame_remind(f,n):
    c=Canvas();t=f/n
    # An alert brings a previously scheduled appointment back to attention.
    c.rect(6,9,38,43,'N');c.rect(9,12,32,37,'W');c.rect(9,12,32,9,'R');c.rect(16,6,4,10,'D');c.rect(30,6,4,10,'D')
    for i in range(3):
        for j in range(3):c.rect(13+i*9,25+j*7,5,4,'B' if (i,j)==(1,1) else 'N')
    c.rect(47,19,26,52,'D');c.rect(50,24,20,40,'C');c.rect(56,66,8,2,'N');d=round(2*sin(t*4*pi));poly(c,[(54,40+d),(56,31+d),(64,31+d),(67,40+d),(69,44+d),(52,44+d)],'Y');c.rect(58,45+d,5,4,'O');line(c,[(45,10+d),(53,15+d)],'O',2);line(c,[(65,10+d),(73,7+d)],'O',2);c.outline();return c


def frame_hope(f,n):
    c=Canvas();t=f/n
    # A gardener looks forward to a small seedling growing successfully.
    c.rect(8,39,23,24,'E');c.rect(8,39,23,6,'h');c.rect(22,49,4,4,'K');line(c,[(16,58),(21,61),(27,58)],'K',1);c.rect(5,63,29,12,'B');poly(c,[(40,57),(70,57),(65,74),(45,74)],'T');c.rect(38,55,34,5,'H');line(c,[(55,55),(55,42)],'G',3);poly(c,[(55,47),(45,37),(43,43),(48,48)],'G');poly(c,[(55,44),(66,34),(68,40),(62,46)],'g')
    c.rect(32,32,5,5,'N');poly(c,[(34,7),(70,7),(76,13),(76,27),(69,33),(43,33),(34,27)],'W');d=round(2*sin(t*2*pi));line(c,[(55,28),(55,19)],'G',2);c.rect(51,11-d,9,11,'M');c.rect(54,14-d,3,4,'Y');c.outline();return c


def frame_worry(f,n):
    c=Canvas();t=f/n
    # A person worries about arriving late for an appointment.
    c.rect(7,39,31,26,'S');c.rect(7,39,31,6,'A');line(c,[(12,46),(20,43)],'H',2);line(c,[(25,43),(33,46)],'H',2);c.rect(15,50,4,4,'K');c.rect(27,50,4,4,'K');line(c,[(15,61),(22,57),(30,61)],'K',2);c.rect(5,65,35,10,'R');c.rect(31,30,5,5,'N');c.rect(37,23,6,6,'N');poly(c,[(42,6),(69,6),(76,13),(76,32),(69,39),(48,39),(42,32)],'W');r=12;x=59;y=22;line(c,[(x+round(r*cos(a*pi/16)),y+round(r*sin(a*pi/16))) for a in range(33)],'D',2);line(c,[(59,22),(59,12)],'D',2);a=t*2*pi;line(c,[(59,22),(59+round(8*cos(a)),22+round(8*sin(a)))],'R',2);c.outline();return c


def frame_consider(f,n):
    c=Canvas();t=f/n
    # A person weighs two alternatives without yet committing to either.
    c.rect(26,48,28,21,'E');c.rect(26,48,28,5,'h');d=round(3*sin(t*2*pi));c.rect(32+d,57,4,3,'K');c.rect(44+d,57,4,3,'K');c.rect(23,69,34,6,'P');c.rect(5,8,28,28,'W');c.rect(47,8,28,28,'W');c.rect(12,15,14,14,'G');poly(c,[(54,23),(61,14),(69,23),(69,29),(54,29)],'O');line(c,[(19,36),(29,44)],'N',2);line(c,[(61,36),(51,44)],'N',2);line(c,[(25,6),(40,6),(55,6)],'D',2);c.rect(38,6,4,6,'D');c.outline();return c


def frame_change_mind(f,n):
    c=Canvas();t=f/n
    # An initially selected option is explicitly deselected in favour of another.
    c.rect(8,8,27,32,'N');c.rect(11,11,21,26,'W');c.rect(47,8,27,32,'N');c.rect(50,11,21,26,'W');c.rect(15,15,13,13,'B');poly(c,[(54,27),(60,15),(67,27)],'G');x=21 if t<.45 else 60;line(c,[(x-7,30),(x-2,35),(x+8,25)],'G',3);c.rect(27,48,26,21,'S');c.rect(27,48,26,5,'H');c.rect(33,57,4,3,'K');c.rect(44,57,4,3,'K');c.rect(24,69,32,6,'B');d=round(3*sin(t*pi));line(c,[(31+d,44),(40,38),(50+d,44)],'O',2);poly(c,[(46+d,39),(54+d,44),(46+d,48)],'O');c.outline();return c

ACTIONS_THOUGHT_REMAINING={
 'imagine':(frame_imagine,'A person pictures an invented scene in a thought bubble.'),
 'dream':(frame_dream,'A sleeping person dreams of flying through a night sky.'),
 'forget':(frame_forget,'A remembered key disappears from a thought bubble and is replaced by uncertainty.'),
 'remind':(frame_remind,'A phone notification draws attention to a marked calendar appointment.'),
 'hope':(frame_hope,'A gardener looks forward to a seedling developing into a flower.'),
 'worry':(frame_worry,'A concerned person thinks about the time and a possible late arrival.'),
 'consider':(frame_consider,'A person weighs two possible alternatives without making a final selection.'),
 'change my mind':(frame_change_mind,'The selected choice changes from one option to another.'),
}
