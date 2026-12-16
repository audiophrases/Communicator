"""Individually authored music and performance scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_guitar(f,n):
    c=Canvas();t=f/n
    # An acoustic guitar with its body, sound hole, frets and vibrating strings.
    poly(c,[(9,39),(19,30),(32,32),(39,39),(48,42),(54,53),(51,65),(40,74),(24,75),(11,67),(6,54)],'T')
    poly(c,[(12,42),(21,34),(31,36),(38,43),(46,46),(49,55),(45,64),(35,70),(23,70),(13,63),(10,53)],'O')
    poly(c,[(31,45),(39,39),(66,10),(72,16),(44,46),(38,52)],'H');poly(c,[(61,12),(67,5),(76,13),(72,21)],'T')
    x,y=31,53;poly(c,[(x+round(8*cos(i*pi/8)),y+round(8*sin(i*pi/8))) for i in range(16)],'D');c.rect(18,60,10,5,'H')
    for i in range(4):
        xx=47+i*5;yy=37-i*5;line(c,[(xx-2,yy-3),(xx+4,yy+3)],'N',1)
    d=round(2*sin(t*8*pi))
    for i in range(3):line(c,[(21+i*2,62+i),(35+i*2+d,47+i),(69+i,12+i)],'W',1)
    c.rect(65,7,3,3,'N');c.rect(74,16,3,3,'N');c.outline();return c


def frame_piano(f,n):
    c=Canvas();t=f/n
    # A piano keyboard with its recognizable arrangement of black and white keys.
    c.rect(5,9,70,62,'D');c.rect(8,12,64,14,'H');c.rect(20,15,40,5,'T');c.rect(8,29,64,36,'N')
    active=(0,2,4,5,4,2)[min(5,int(t*6))]
    for i in range(8):
        x=9+i*8;c.rect(x,30,7,33,'W' if i!=active else 'C')
        if i==active:c.rect(x,58,7,5,'B')
    for i in (0,1,3,4,5):c.rect(14+i*8,29,6,20,'D');c.rect(15+i*8,30,3,17,'K')
    c.rect(9,71,6,5,'H');c.rect(65,71,6,5,'H');c.outline();return c


def frame_band(f,n):
    c=Canvas();t=f/n
    # Three musicians play distinct instruments together as a band.
    for x,col,skin,hair in ((15,'B','E','h'),(40,'P','S','H'),(65,'G','S','A')):
        c.rect(x-7,17,15,15,skin);c.rect(x-7,17,15,5,hair);c.rect(x-4,25,3,3,'K');c.rect(x+3,25,3,3,'K');c.rect(x-9,32,19,26,col);c.rect(x-8,58,6,15,'D');c.rect(x+3,58,6,15,'D')
    poly(c,[(7,47),(17,43),(23,47),(23,58),(14,63),(6,57)],'O');line(c,[(17,50),(28,34)],'T',4);d=round(3*sin(t*4*pi));line(c,[(8,36),(12,42),(17,49+d)],'E',3)
    c.rect(28,49,24,17,'R');c.rect(31,52,18,11,'W');c.rect(30,46,20,4,'N');line(c,[(35,39),(33,46-d)],'T',2);line(c,[(45,39),(47,46+d)],'T',2)
    c.rect(54,47,22,10,'D');c.rect(56,48,18,6,'W');c.rect(60,48,2,4,'K');c.rect(66,48,2,4,'K');line(c,[(57,57),(57,72)],'N',2);line(c,[(73,57),(73,72)],'N',2)
    c.outline();return c


def frame_music(f,n):
    c=Canvas();t=f/n
    # Notes on a musical staff correspond to sound waves from a speaker.
    for y in (10,16,22,28,34):line(c,[(6,y),(74,y)],'N',1)
    for i,(x,y) in enumerate(((15,28),(29,22),(43,16),(57,25))):
        col='P' if i==min(3,int(t*4)) else 'D';poly(c,[(x-5,y),(x-2,y-3),(x+4,y-3),(x+6,y),(x+3,y+3),(x-3,y+3)],col);c.rect(x+4,y-15,2,16,col)
    poly(c,[(7,49),(19,49),(30,40),(30,73),(19,64),(7,64)],'B')
    for i in range(3):
        x=35+i*8;h=7+i*3+round(2*sin(t*4*pi+i));line(c,[(x,57-h),(x+4,57),(x,57+h)],'O',2)
    c.outline();return c


def frame_song(f,n):
    c=Canvas();t=f/n
    # A song combines sung words with musical accompaniment.
    c.rect(7,15,24,24,'E');c.rect(7,15,24,6,'h');c.rect(23,27,4,4,'K');c.rect(5,39,28,34,'P')
    d=round(2*sin(t*4*pi));c.rect(25,34-d,6,3+2*abs(d),'K');line(c,[(28,43),(37,38)],'E',5);c.rect(35,31,7,12,'D')
    c.rect(47,9,28,63,'W');c.rect(47,9,28,5,'B')
    for i,y in enumerate((21,35,49)):
        c.rect(52,y,18,2,'N');c.rect(52,y+4,13,2,'N')
        if i==min(2,int(t*3)):c.rect(50,y+8,21,3,'G')
    c.rect(36,15,4,5,'P');line(c,[(39,17),(39,7),(45,9)],'P',2);c.outline();return c


def frame_concert(f,n):
    c=Canvas();t=f/n
    # Musicians perform on a lit stage in front of a live audience.
    c.rect(5,5,70,51,'D');c.rect(5,5,70,7,'N');c.rect(5,51,70,8,'T')
    d=round(7*sin(t*2*pi));poly(c,[(16,12),(10+d,48),(36+d,48)],'Y');poly(c,[(64,12),(43-d,48),(71-d,48)],'C')
    for x,col in ((24,'P'),(54,'G')):
        c.rect(x-6,23,13,13,'S');c.rect(x-6,23,13,4,'H');c.rect(x-8,36,17,15,col);c.rect(x-6,48,5,6,'D');c.rect(x+3,48,5,6,'D')
    c.rect(19,39,13,8,'O');line(c,[(27,42),(37,28)],'T',3);c.rect(60,31,4,6,'D');line(c,[(60,36),(60,52)],'D',2)
    for i,x in enumerate((11,30,49,68)):
        c.rect(x-6,63,13,12,('H','h','A','h')[i]);c.rect(x-8,75,17,3,'B');line(c,[(x+7,74),(x+10,60+round(4*sin(t*4*pi+i)))],'S',3)
    c.outline();return c


def frame_performance(f,n):
    c=Canvas();t=f/n
    # A solo stage performer moves through a rehearsed pose before an audience.
    c.rect(5,5,70,53,'D');poly(c,[(5,5),(22,5),(18,28),(5,47)],'R');poly(c,[(75,5),(58,5),(62,28),(75,47)],'R');poly(c,[(30,10),(50,10),(64,54),(16,54)],'Y')
    c.rect(33,18,14,14,'E');c.rect(33,18,14,5,'h');c.rect(36,26,3,3,'K');c.rect(43,26,3,3,'K');c.rect(32,32,16,17,'P')
    d=round(9*sin(t*2*pi));line(c,[(32,35),(22,37-d),(17,28-d)],'E',4);line(c,[(48,35),(58,37+d),(63,28+d)],'E',4);line(c,[(35,48),(29,57)],'D',4);line(c,[(45,48),(51,57)],'D',4)
    c.rect(5,58,70,4,'T')
    for i,x in enumerate((15,40,65)):c.rect(x-7,66,15,11,('h','H','A')[i])
    c.outline();return c


def frame_dancing(f,n):
    c=Canvas();t=f/n
    # A dancer shifts weight rhythmically while keeping a balanced dance posture.
    d=round(5*sin(t*2*pi));x=40+d;c.rect(x-9,8,19,19,'S');c.rect(x-9,8,19,6,'A');c.rect(x-5,19,3,3,'K');c.rect(x+3,19,3,3,'K');line(c,[(x-4,24),(x,26),(x+4,24)],'K',1)
    poly(c,[(x-8,27),(x+8,27),(x+11,43),(x-11,43)],'P');poly(c,[(x-11,43),(x+11,43),(x+19,54),(x-19,54)],'M')
    a=round(8*sin(t*2*pi));line(c,[(x-8,30),(x-20,34-a),(x-27,24-a)],'S',5);line(c,[(x+8,30),(x+20,34+a),(x+27,24+a)],'S',5)
    line(c,[(x-7,54),(x-12-a,63),(x-18-a,70)],'S',5);line(c,[(x+7,54),(x+11+a,64),(x+9+a,71)],'S',5);c.rect(x-21-a,70,9,4,'D');c.rect(x+6+a,71,9,4,'D')
    c.rect(8,10,5,5,'B');line(c,[(12,12),(12,3),(19,6)],'B',2);c.rect(64,13,5,5,'G');line(c,[(68,15),(68,6),(75,9)],'G',2);c.outline();return c

SCHOOL_MUSIC={
 'guitar':(frame_guitar,'An acoustic guitar with frets, sound hole and vibrating strings.'),
 'piano':(frame_piano,'A recognizable piano keyboard plays a sequence of notes.'),
 'band':(frame_band,'Three musicians perform together using guitar, drums and keyboard.'),
 'music':(frame_music,'Musical notes on a staff correspond to sound from a speaker.'),
 'song':(frame_song,'A singer performs words set to music, with a lyric sheet.'),
 'concert':(frame_concert,'Musicians perform on an illuminated stage before a live audience.'),
 'performance':(frame_performance,'A solo performer moves through a rehearsed stage pose before an audience.'),
 'dancing':(frame_dancing,'A dancer rhythmically shifts weight and moves their arms and feet.'),
}
