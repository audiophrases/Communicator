"""Individually authored classroom object animations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_classroom(f,n):
    c=Canvas();t=f/n
    # Perspective view of a classroom with a board, teacher's desk and pupil desks.
    poly(c,[(5,8),(75,8),(75,48),(61,74),(19,74),(5,48)],'L');c.rect(9,12,62,34,'W')
    c.rect(23,15,34,19,'T');c.rect(26,18,28,13,'g');c.rect(30,22,18,2,'W');c.rect(30,26,12,2,'W')
    c.rect(46,37,18,7,'H');c.rect(48,44,3,7,'T');c.rect(59,44,3,7,'T')
    c.rect(10,17,10,19,'B');c.rect(12,19,6,15,'C');c.rect(14,19,2,15,'W')
    for x,y,w in ((15,43,20),(43,47,24),(12,60,26),(45,64,28)):
        poly(c,[(x,y),(x+w,y),(x+w+2,y+5),(x-2,y+5)],'T');c.rect(x,y+5,3,8,'H');c.rect(x+w-3,y+5,3,8,'H');c.rect(x+5,y+1,8,3,'W')
    d=round(2*sin(t*2*pi));c.rect(36,35+d,8,8,'E');c.rect(36,35+d,8,3,'h');c.rect(35,43+d,10,10,'B')
    c.outline();return c


def frame_desk(f,n):
    c=Canvas();t=f/n
    # A school desk with its writing surface, supporting legs and a sliding notebook.
    poly(c,[(13,21),(59,21),(73,39),(7,39)],'T');c.rect(7,39,66,8,'H');c.rect(13,47,7,27,'D');c.rect(60,47,7,27,'D');c.rect(20,54,40,4,'N')
    d=round(4*sin(t*2*pi));poly(c,[(26+d,25),(47+d,25),(54+d,34),(22+d,34)],'B');poly(c,[(27+d,26),(46+d,26),(50+d,32),(25+d,32)],'W');line(c,[(35+d,26),(36+d,32)],'N',1)
    line(c,[(52,28),(63,34)],'Y',3);c.rect(61,33,3,2,'K')
    c.outline();return c


def frame_board(f,n):
    c=Canvas();t=f/n
    # A traditional classroom chalkboard with a chalk line appearing on its surface.
    c.rect(5,9,70,56,'T');c.rect(9,13,62,48,'g');c.rect(12,16,56,3,'G')
    line(c,[(19,48),(19,25),(28,25),(33,33),(28,39),(19,39)],'W',3)
    x=39+round(22*min(1,t*1.7));line(c,[(39,46),(x,46)],'W',3);c.rect(x,44,7,4,'N')
    c.rect(10,65,60,6,'H');c.rect(14,62,13,5,'N');c.rect(55,62,9,4,'W');c.outline();return c


def frame_whiteboard(f,n):
    c=Canvas();t=f/n
    # A bright dry-erase whiteboard with coloured markings and its marker tray.
    c.rect(5,7,70,55,'N');c.rect(9,11,62,47,'W');c.rect(13,15,54,3,'L')
    line(c,[(18,43),(30,24),(42,43),(18,43)],'B',3);c.rect(48,24,14,3,'R');c.rect(48,32,14,3,'R')
    x=48+round(12*min(1,t*1.7));line(c,[(48,42),(x,42)],'G',3);c.rect(x,40,8,5,'G');c.rect(x+6,40,2,5,'D')
    c.rect(8,62,64,7,'N');c.rect(14,59,15,5,'B');c.rect(34,59,13,5,'R');c.rect(54,58,14,7,'D')
    c.outline();return c


def frame_pencil(f,n):
    c=Canvas();t=f/n
    # A wooden graphite pencil shown diagonally, making a short graphite mark.
    d=round(4*sin(t*2*pi));poly(c,[(17+d,59),(53+d,12),(65+d,21),(29+d,68)],'Y');poly(c,[(23+d,64),(59+d,17),(65+d,21),(29+d,68)],'O');poly(c,[(17+d,59),(29+d,68),(9+d,75)],'T');poly(c,[(13+d,68),(18+d,71),(9+d,75)],'K')
    poly(c,[(53+d,12),(58+d,5),(70+d,14),(65+d,21)],'N');poly(c,[(58+d,5),(62+d,1),(74+d,10),(70+d,14)],'M')
    line(c,[(8,76),(22+round(8*t),76)],'D',2);c.outline();return c


def frame_notebook(f,n):
    c=Canvas();t=f/n
    # An open spiral-bound notebook reveals ruled pages and a turning corner.
    c.rect(8,9,64,65,'B');c.rect(14,12,54,59,'W');c.rect(16,14,3,55,'N')
    for y in range(18,68,8):line(c,[(23,y),(63,y)],'C',1);line(c,[(10,y),(18,y)],'D',3)
    line(c,[(26,15),(26,68)],'M',1)
    d=round(10*min(1,t*1.7));poly(c,[(68,71),(53-d,71),(68,53-d)],'N');poly(c,[(68,71),(56-d,66),(68,53-d)],'L')
    c.outline();return c


def frame_scissors(f,n):
    c=Canvas();t=f/n
    # Two metal blades pivot at the rivet as the handles open and close.
    a=.16+.3*(1+sin(t*2*pi))/2;cx,cy=40,41
    for s,col in ((-1,'N'),(1,'n')):
        dx=round(35*sin(a))*s;dy=round(35*cos(a));poly(c,[(cx-4,cy),(cx+dx-4,cy-dy),(cx+dx+2,cy-dy+3),(cx+4,cy+4)],col)
        hx=cx-round(17*sin(a))*s;hy=cy+19;line(c,[(cx,cy),(hx,hy)],'D',5)
        line(c,[(hx+round(9*cos(i*pi/12)),hy+round(11*sin(i*pi/12))) for i in range(25)],'R',5)
    c.rect(37,38,7,7,'D');c.rect(39,40,3,3,'W');c.outline();return c


def frame_glue(f,n):
    c=Canvas();t=f/n
    # A school glue stick twists up from its cylindrical container.
    d=round(10*min(1,t*1.7));poly(c,[(18,26),(48,26),(48,65),(43,73),(23,73),(18,65)],'B');c.rect(21,32,24,27,'W');c.rect(24,38,18,7,'Y');c.rect(24,48,18,3,'N');c.rect(24,54,13,3,'N')
    c.rect(22,16-d,22,15+d,'W');c.rect(24,14-d,18,5,'N');c.rect(18,65,30,7,'b')
    for x in range(21,48,5):c.rect(x,66,2,5,'B')
    c.rect(55,38,17,32,'O');c.rect(55,38,17,6,'o');c.rect(59,43,9,23,'Y');c.outline();return c

SCHOOL_OBJECTS={
 'classroom':(frame_classroom,'A classroom contains a chalkboard, teacher’s desk and pupil desks.'),
 'desk':(frame_desk,'A school desk with a writing surface, legs and a notebook.'),
 'board':(frame_board,'A classroom chalkboard with chalk markings; classroom-board sense.'),
 'whiteboard':(frame_whiteboard,'A dry-erase whiteboard with coloured marker markings and tray.'),
 'pencil':(frame_pencil,'A wooden graphite pencil with a sharpened point and eraser.'),
 'notebook':(frame_notebook,'A spiral-bound notebook with ruled pages and a turning corner.'),
 'scissors':(frame_scissors,'Two blades pivot open and closed around the central rivet.'),
 'glue':(frame_glue,'A school glue stick twists up from its container.'),
}
