"""Individually drawn engagement, enjoyment and social evaluation. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_boring(f,n):
    c=Canvas();t=f/n
    # A monotonous presentation repeats identical marks while its audience loses attention.
    c.rect(6,5,68,70,'L');c.rect(9,8,62,35,'D');c.rect(13,12,54,27,'W')
    for i in range(4):c.rect(18,16+i*6,39,2,'N')
    for x,col in ((22,'B'),(55,'P')):
        c.rect(x-9,47,18,16,'S');c.rect(x-9,47,18,5,'H');c.rect(x-5,55,4,2,'K');c.rect(x+2,55,4,2,'K');c.rect(x-11,63,22,12,col)
    y=42-round(7*sin(t*pi));line(c,[(38,y),(43,y),(38,y+5),(43,y+5)],'N',2);c.outline();return c


def frame_interesting(f,n):
    c=Canvas();t=f/n
    # A natural-history display reveals a fossil inside a rock under a magnifier.
    poly(c,[(7,25),(20,12),(45,9),(64,19),(73,42),(64,62),(42,73),(15,65),(5,47)],'T');poly(c,[(14,27),(25,19),(44,16),(59,26),(62,47),(49,60),(26,60),(14,46)],'L')
    pts=[]
    for i in range(60):a=i*pi/11;r=18*(1-i/60);pts.append((34+round(r*cos(a)),38+round(r*sin(a))))
    line(c,pts,'H',3)
    x=34+round(5*sin(t*2*pi));y=38
    line(c,[(x+14,y+14),(x+31,y+31)],'D',7);line(c,[(x+14,y+14),(x+29,y+29)],'B',4)
    line(c,[(x+round(21*cos(i*pi/24)),y+round(21*sin(i*pi/24))) for i in range(49)],'D',4);line(c,[(x-13,y-12),(x-7,y-17)],'W',3);c.outline();return c


def frame_exciting(f,n):
    c=Canvas();t=f/n
    # A roller coaster follows a steep track with passengers raising their arms.
    c.rect(5,5,70,69,'C');c.rect(5,70,70,4,'G');pts=[(5,55),(15,32),(25,15),(35,18),(45,39),(55,57),(65,45),(75,25)];line(c,pts,'D',5);line(c,[(x,y+5) for x,y in pts],'N',3)
    for x,y in pts[1:-1]:line(c,[(x,y+5),(x,70)],'N',2)
    i=min(6,int(t*7));q=t*7-i;x=round(pts[i][0]+q*(pts[i+1][0]-pts[i][0]));y=round(pts[i][1]+q*(pts[i+1][1]-pts[i][1]));c.rect(x-8,y-7,17,7,'R');c.rect(x-5,y-12,5,5,'S');c.rect(x+2,y-12,5,5,'E');line(c,[(x-5,y-9),(x-8,y-15)],'S',2);line(c,[(x+6,y-9),(x+9,y-15)],'E',2);c.outline();return c


def frame_funny(f,n):
    c=Canvas();t=f/n
    # An unexpected silly costume provokes visible laughter in a companion.
    c.rect(7,24,27,26,'S');c.rect(7,24,27,6,'A');c.rect(12,35,5,4,'K');c.rect(25,35,5,4,'K');c.rect(17,40,9,7,'R');poly(c,[(4,23),(17,4),(30,15),(37,23)],'P');c.rect(16,6,6,6,'Y');c.rect(8,50,25,23,'G');poly(c,[(7,50),(20,57),(33,50),(33,62),(20,56),(7,62)],'Y')
    d=round(3*sin(t*4*pi));c.rect(46,27+d,24,24,'E');c.rect(46,27+d,24,5,'h');line(c,[(50,36+d),(54,33+d),(57,36+d)],'K',2);line(c,[(60,36+d),(64,33+d),(67,36+d)],'K',2);poly(c,[(50,42+d),(67,42+d),(63,48+d),(54,48+d)],'K');c.rect(52,42+d,13,3,'W');c.rect(44,51+d,28,21-d,'B');line(c,[(72,24+d),(76,20+d)],'O',2);c.outline();return c


def frame_amazing(f,n):
    c=Canvas();t=f/n
    # A viewer looks up in astonishment at a spectacular expanding firework.
    c.rect(5,5,70,70,'D');x,y=43,27;r=6+round(22*sin(t*pi))
    for i in range(12):a=i*pi/6;line(c,[(x+round(r*.4*cos(a)),y+round(r*.4*sin(a))),(x+round(r*cos(a)),y+round(r*sin(a)))],('Y','M','C')[i%3],2)
    c.rect(41,25,5,5,'W');poly(c,[(11,46),(21,38),(33,42),(37,53),(31,63),(18,63),(9,55)],'S');c.rect(10,45,9,5,'H');c.rect(27,45,5,6,'W');c.rect(30,45,2,4,'K');c.rect(31,54,5,5,'K');poly(c,[(18,63),(31,63),(40,75),(7,75)],'B');c.outline();return c


def frame_favourite(f,n):
    c=Canvas();t=f/n
    # One book is repeatedly selected from a row of personal choices.
    c.rect(5,65,70,6,'H');c.rect(9,26,17,39,'N');c.rect(11,29,13,31,'B');c.rect(12,32,8,3,'W');c.rect(54,26,17,39,'N');c.rect(56,29,13,31,'G');c.rect(57,32,8,3,'W')
    d=round(8*sin(t*pi));c.rect(30,22-d,20,43,'R');c.rect(32,25-d,16,34,'M');poly(c,[(40,34-d),(35,29-d),(31,32-d),(32,39-d),(40,46-d),(48,39-d),(49,32-d),(45,29-d)],'W');c.rect(34,53-d,12,3,'W');c.outline();return c


def frame_popular(f,n):
    c=Canvas();t=f/n
    # Many people converge on one public performance, indicating widespread popularity.
    c.rect(5,5,70,70,'L');c.rect(26,7,28,27,'P');c.rect(34,10,12,12,'S');c.rect(34,10,12,4,'H');c.rect(33,22,14,10,'B');line(c,[(47,25),(52,18)],'S',3)
    for i,(x,y) in enumerate(((15,41),(32,43),(48,43),(65,41),(23,60),(40,62),(57,60))):
        c.rect(x-5,y-5,10,10,('S','E')[i%2]);c.rect(x-5,y-5,10,3,('H','h')[i%2]);c.rect(x-6,y+5,12,9,('G','R','B','P')[i%4]);d=round(3*sin(t*4*pi+i));line(c,[(x-5,y+7),(x-9,y+1+d)],'S' if i%2==0 else 'E',3)
    c.outline();return c


def frame_famous(f,n):
    c=Canvas();t=f/n
    # A recognizable celebrity portrait appears on a magazine cover amid camera flashes.
    c.rect(17,5,46,70,'N');c.rect(20,8,40,64,'B');c.rect(23,11,34,7,'W');c.rect(23,21,34,38,'L');c.rect(30,24,20,23,'S');c.rect(30,24,20,6,'A');c.rect(34,34,4,4,'K');c.rect(43,34,4,4,'K');line(c,[(34,42),(40,45),(46,42)],'K',2);c.rect(27,47,26,12,'P');c.rect(24,62,32,3,'W');c.rect(24,67,22,2,'C')
    for i,(x,y) in enumerate(((8,21),(71,34),(8,58))):
        r=3+round(4*(.5+.5*sin(t*4*pi+i)));poly(c,[(x,y-r),(x+2,y-2),(x+r,y),(x+2,y+2),(x,y+r),(x-2,y+2),(x-r,y),(x-2,y-2)],'Y')
    c.outline();return c

ENGAGEMENT={
 'boring':(frame_boring,'A monotonous repetitive presentation fails to engage its audience.'),
 'interesting':(frame_interesting,'A fossil display invites close examination under a moving magnifier.'),
 'exciting':(frame_exciting,'A roller coaster carries passengers over a steep track.'),
 'funny':(frame_funny,'An unexpected silly costume provokes laughter in a companion.'),
 'amazing':(frame_amazing,'A viewer looks up in astonishment at a spectacular expanding firework.'),
 'favourite':(frame_favourite,'One heart-marked book is selected from several personal choices.'),
 'popular':(frame_popular,'Many people gather around the same performer.'),
 'famous':(frame_famous,'A celebrity portrait appears on a magazine cover amid camera flashes.'),
}
