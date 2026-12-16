"""Individually authored social events and leisure activities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_birthday(f,n):
    c=Canvas();t=f/n
    c.rect(8,67,64,5,'N');c.rect(12,48,56,19,'T');c.rect(12,48,56,6,'M');c.rect(20,34,40,14,'L');c.rect(20,34,40,5,'M')
    for x in (28,40,52):
        c.rect(x-2,20,5,14,'B');c.rect(x-2,25,5,3,'W');d=round(2*sin(t*4*pi+x));poly(c,[(x,10+d),(x+4,16),(x+2,20),(x-2,20),(x-4,16)],'O');c.rect(x-1,15,3,4,'Y')
    for x,y,col in ((8,11,'R'),(67,9,'P')):
        poly(c,[(x-5,y),(x+5,y),(x+8,y+7),(x+5,y+14),(x,y+18),(x-5,y+14),(x-8,y+7)],col);line(c,[(x,y+18),(x+3,y+25),(x,y+32)],'N',1)
    c.outline();return c


def frame_party(f,n):
    c=Canvas();t=f/n
    line(c,[(4,5),(40,13),(76,5)],'T',2)
    for i,x in enumerate((7,20,33,46,59,72)):
        y=5+round(8*(1-abs(x-40)/40));poly(c,[(x-5,y),(x+5,y),(x,y+11)],('R','Y','B','G','P','O')[i])
    for i,(x,col,skin,hair) in enumerate(((15,'B','E','h'),(40,'P','S','H'),(65,'G','S','A'))):
        d=round(3*sin(t*2*pi+i));y=27+d;c.rect(x-7,y,15,16,skin);c.rect(x-7,y,15,5,hair);c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');line(c,[(x-3,y+12),(x,y+14),(x+3,y+12)],'K',1);c.rect(x-9,y+16,19,21,col);line(c,[(x-8,y+20),(x-15,y+10)],skin,4);line(c,[(x+8,y+20),(x+14,y+11)],skin,4);c.rect(x-7,y+37,5,10,'D');c.rect(x+3,y+37,5,10,'D')
    c.outline();return c


def frame_festival(f,n):
    c=Canvas();t=f/n
    # An outdoor festival has multiple attractions, decorated stalls and visitors.
    c.rect(5,58,70,16,'G')
    for i,(x,col) in enumerate(((6,'R'),(30,'B'),(54,'P'))):
        c.rect(x+2,35,18,23,'T');poly(c,[(x,35),(x+5,23),(x+17,23),(x+22,35)],col);c.rect(x+4,39,14,9,'D');c.rect(x+2,50,18,4,'H')
    line(c,[(4,6),(40,14),(76,6)],'D',1)
    for i,x in enumerate(range(8,75,11)):
        y=7+round(7*(1-abs(x-40)/40));poly(c,[(x-4,y),(x+4,y),(x,y+9)],('Y','G','R','C')[i%4])
    for i,x in enumerate((15,38,62)):
        dx=round(4*sin(t*2*pi+i));c.rect(x+dx-4,57,9,8,'S');c.rect(x+dx-5,65,11,8,('P','O','B')[i])
    c.outline();return c


def frame_invitation(f,n):
    c=Canvas();t=f/n
    d=round(14*min(1,t*1.7));y=22-d
    c.rect(7,38,66,34,'T');poly(c,[(7,38),(40,17),(73,38)],'L')
    c.rect(16,y,48,47,'W');c.rect(19,y+3,42,41,'P');c.rect(22,y+6,36,35,'W')
    c.rect(27,y+11,26,4,'P');c.rect(27,y+18,20,2,'N');c.rect(27,y+23,24,2,'N')
    poly(c,[(37,y+31),(33,y+26),(29,y+27),(28,y+32),(37,y+39),(46,y+32),(45,y+27),(41,y+26)],'M')
    poly(c,[(7,38),(40,57),(73,38),(73,72),(7,72)],'L');line(c,[(7,72),(31,53)],'T',2);line(c,[(73,72),(49,53)],'T',2)
    c.outline();return c


def frame_holiday(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'C');c.rect(5,45,70,29,'Y');c.rect(5,34,70,12,'B');c.rect(57,12,12,12,'Y')
    for i in range(4):c.rect(7+i*17,39+round(2*sin(t*2*pi+i)),12,2,'W')
    line(c,[(28,30),(28,65)],'H',3);poly(c,[(5,32),(13,20),(27,15),(42,20),(51,32)],'R');poly(c,[(16,32),(23,19),(28,15),(32,32)],'W')
    c.rect(45,53,24,18,'O');c.rect(43,56,4,12,'H');c.rect(67,56,4,12,'H');line(c,[(51,53),(51,48),(63,48),(63,53)],'H',2);c.rect(52,59,10,7,'L')
    c.outline();return c


def frame_hobby(f,n):
    c=Canvas();t=f/n
    # Personal free-time activity: a smiling person chooses to paint for pleasure.
    c.rect(8,9,25,24,'S');c.rect(8,9,25,7,'A');c.rect(13,22,4,4,'K');c.rect(25,22,4,4,'K');line(c,[(16,29),(21,31),(26,29)],'K',1);c.rect(6,33,29,39,'G')
    c.rect(46,8,27,42,'T');c.rect(49,11,21,36,'W');c.rect(49,32,21,15,'C');poly(c,[(49,33),(57,21),(69,33)],'B');c.rect(61,15,6,6,'Y')
    line(c,[(50,50),(45,73)],'H',3);line(c,[(68,50),(73,73)],'H',3);line(c,[(59,49),(59,74)],'H',2)
    d=round(4*sin(t*2*pi));line(c,[(30,40),(38,45),(48,34+d)],'S',5);line(c,[(48,34+d),(57,25+d)],'T',2);c.rect(56,24+d,4,4,'B')
    c.outline();return c


def frame_fun(f,n):
    c=Canvas();t=f/n
    # Two friends enjoy a playful activity together, with expressive smiles.
    for i,(x,col,skin,hair) in enumerate(((18,'B','E','h'),(62,'P','S','H'))):
        y=14+round(3*sin(t*2*pi+i*pi));c.rect(x-10,y,21,23,skin);c.rect(x-10,y,21,6,hair);line(c,[(x-6,y+12),(x-3,y+9),(x,y+12)],'K',2);line(c,[(x+2,y+12),(x+5,y+9),(x+8,y+12)],'K',2);poly(c,[(x-6,y+16),(x+6,y+16),(x+3,y+21),(x-3,y+21)],'K');c.rect(x-12,y+23,25,22,col);line(c,[(x-6,y+45),(x-10,y+58)],'D',5);line(c,[(x+6,y+45),(x+10,y+58)],'D',5)
    y=30-round(18*abs(sin(t*pi)));poly(c,[(40+round(8*cos(i*pi/8)),y+round(8*sin(i*pi/8))) for i in range(16)],'Y');c.rect(37,y-3,6,3,'W')
    line(c,[(29,43),(35,33)],'E',5);line(c,[(51,43),(45,33)],'S',5);c.outline();return c


def frame_game(f,n):
    c=Canvas();t=f/n
    # A tabletop board game includes a path, player tokens and a die.
    c.rect(5,5,70,70,'T');c.rect(8,8,64,64,'L')
    path=[(12,12),(25,12),(38,12),(51,12),(51,25),(51,38),(38,38),(25,38),(12,38),(12,51),(25,51),(38,51),(51,51)]
    for i,(x,y) in enumerate(path):c.rect(x,y,11,11,('C','W','G','Y')[i%4])
    i=min(4,int(t*5));x,y=path[i];c.rect(x+3,y+2,6,8,'R');c.rect(x+4,y,4,4,'R')
    c.rect(29,23,16,12,'W');c.rect(32,26,3,3,'D');c.rect(39,29,3,3,'D');c.rect(56,57,12,12,'B');c.rect(59,55,6,6,'B');c.outline();return c

SCHOOL_EVENTS={
 'birthday':(frame_birthday,'A birthday cake with lit candles and celebratory balloons.'),
 'party':(frame_party,'Friends celebrate together beneath colourful decorations.'),
 'festival':(frame_festival,'An outdoor festival contains decorated stalls, attractions and visitors.'),
 'invitation':(frame_invitation,'A decorated invitation card emerges from its envelope.'),
 'holiday':(frame_holiday,'A suitcase, beach umbrella and seaside setting represent a holiday.'),
 'hobby':(frame_hobby,'A person enjoys painting as a chosen free-time activity.'),
 'fun':(frame_fun,'Two smiling friends enjoy playing with a ball.'),
 'game':(frame_game,'Player tokens move along a tabletop board game path.'),
}
