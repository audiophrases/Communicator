"""Individually authored media and visual arts scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_camera(f,n):
    c=Canvas();t=f/n
    c.rect(6,23,68,46,'D');c.rect(9,26,62,39,'N');c.rect(9,26,62,7,'n');c.rect(16,16,19,10,'D');c.rect(19,18,13,5,'C');c.rect(56,18,12,7,'D');c.rect(59,12,7,6,'R')
    for r,col in ((22,'K'),(18,'D'),(14,'B'),(10,'b'),(5,'C')):
        poly(c,[(42+round(r*cos(i*pi/16)),46+round(r*sin(i*pi/16))) for i in range(32)],col)
    c.rect(33,34,8,4,'W');c.rect(31,39,4,5,'C');c.rect(14,37,8,22,'D')
    if .45<t<.65:
        for a in (-2.5,-1.6,-.7):line(c,[(62+round(8*cos(a)),12+round(8*sin(a))),(62+round(14*cos(a)),12+round(14*sin(a)))],'Y',2)
    c.outline();return c


def frame_photo(f,n):
    c=Canvas();t=f/n
    # A printed photograph develops into a permanent landscape image.
    c.rect(8,5,64,70,'N');c.rect(11,8,58,64,'W');c.rect(16,13,48,44,'C')
    if t>.12:c.rect(51,19,9,9,'Y')
    if t>.24:poly(c,[(16,45),(31,26),(45,45),(54,33),(64,45),(64,57),(16,57)],'B')
    if t>.36:poly(c,[(16,49),(28,43),(40,49),(52,43),(64,50),(64,57),(16,57)],'G')
    if t>.48:c.rect(24,43,12,12,'T');poly(c,[(21,43),(30,35),(39,43)],'R');c.rect(28,48,4,7,'H')
    c.outline();return c


def frame_video(f,n):
    c=Canvas();t=f/n
    # A recorded moving image plays in a video player with a progressing timeline.
    c.rect(5,9,70,62,'D');c.rect(8,12,64,42,'C');c.rect(8,43,64,11,'G');c.rect(55,17,10,10,'Y')
    x=17+round(34*t);c.rect(x,29,12,10,'E');c.rect(x,29,12,3,'h');c.rect(x-1,39,14,9,'R');d=round(4*sin(t*8*pi));line(c,[(x+3,47),(x+3-d,53)],'D',3);line(c,[(x+9,47),(x+9+d,53)],'D',3)
    c.rect(12,58,3,7,'W');c.rect(17,58,3,7,'W');c.rect(27,61,40,3,'N');c.rect(27,61,1+round(39*t),3,'R');c.rect(26+round(39*t),59,4,7,'W')
    c.outline();return c


def frame_film(f,n):
    c=Canvas();t=f/n
    # A strip of photographic film passes through a movie projector.
    c.rect(6,9,38,53,'D');c.rect(10,12,30,47,'n')
    for i in range(4):
        y=14+i*11;c.rect(8,y,4,6,'W');c.rect(38,y,4,6,'W');c.rect(14,y,22,9,'C');c.rect(14,y+6,22,3,'G');c.rect(18+((i+f//3)%4)*4,y+2,4,4,'R')
    c.rect(47,24,24,25,'N');c.rect(50,27,18,19,'D');c.rect(69,30,6,12,'B')
    for x,y in ((53,17),(66,12)):
        poly(c,[(x+round(8*cos(i*pi/8)),y+round(8*sin(i*pi/8))) for i in range(16)],'N')
        for i in range(3):a=t*2*pi+i*2*pi/3;c.rect(x+round(4*cos(a))-1,y+round(4*sin(a))-1,3,3,'D')
    c.rect(52,49,5,12,'D');c.rect(63,49,5,12,'D');c.rect(47,62,25,5,'T');c.outline();return c


def frame_movie(f,n):
    c=Canvas();t=f/n
    # A fictional scene plays on a large cinema screen above rows of seats.
    c.rect(5,5,70,70,'D');c.rect(10,10,60,37,'W');c.rect(13,13,54,31,'B');c.rect(13,34,54,10,'g')
    c.rect(47,18,13,16,'T');poly(c,[(45,18),(53,12),(62,18)],'R');c.rect(51,25,5,9,'D')
    x=19+round(20*min(1,t*1.7));c.rect(x,24,7,7,'S');c.rect(x-1,31,9,10,'P');c.rect(x,41,3,3,'D');c.rect(x+5,41,3,3,'D')
    for i,x in enumerate((16,40,64)):
        c.rect(x-7,50,15,12,('H','h','A')[i]);c.rect(x-10,62,21,12,'R');c.rect(x-8,65,17,6,'r')
    c.outline();return c


def frame_TV(f,n):
    c=Canvas();t=f/n
    # A home television displays changing channels and stands on a low cabinet.
    c.rect(5,10,70,50,'D');c.rect(9,14,62,40,'N');c.rect(12,17,56,34,'C');c.rect(36,60,8,6,'D');c.rect(22,66,36,4,'D');c.rect(8,70,64,5,'T')
    if t<.5:
        c.rect(12,39,56,12,'G');poly(c,[(12,39),(28,22),(45,39)],'B');c.rect(53,21,9,9,'Y')
    else:
        c.rect(12,17,56,34,'b');c.rect(33,22,15,15,'S');c.rect(33,22,15,4,'H');c.rect(29,37,23,14,'G');c.rect(17,44,13,3,'W');c.rect(53,44,10,3,'W')
    c.rect(64,56,4,2,'G');c.outline();return c


def frame_drawing(f,n):
    c=Canvas();t=f/n
    # A pencil sketch of a tree appears as successive graphite strokes.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W')
    strokes=[[(31,60),(34,42),(43,42),(46,60),(31,60)],[(34,42),(23,38),(19,29),(25,20),(35,18),(40,12),(49,16),(55,23),(59,34),(51,40),(43,42)],[(34,46),(28,34)],[(43,44),(50,31)],[(17,61),(61,61)]]
    for i,pts in enumerate(strokes):
        if t>.07+i*.13:line(c,pts,'D',2)
    x=47+round(5*sin(t*4*pi));y=43+round(7*sin(t*2*pi));poly(c,[(x,y),(x+13,y-25),(x+19,y-22),(x+6,y+3)],'Y');poly(c,[(x,y),(x+6,y+3),(x-2,y+7)],'T');c.rect(x-2,y+5,3,3,'K');c.outline();return c


def frame_painting(f,n):
    c=Canvas();t=f/n
    # A finished framed painting displays a still life and visible brushwork.
    c.rect(7,5,66,70,'T');c.rect(11,9,58,62,'H');c.rect(15,13,50,54,'L');c.rect(15,51,50,16,'O')
    poly(c,[(31,34),(49,34),(47,42),(53,54),(48,62),(32,62),(27,54),(33,42)],'B');c.rect(32,51,5,8,'C')
    for x,y in ((33,25),(47,22),(41,16)):
        line(c,[(40,36),(x,y)],'G',2);c.rect(x-4,y-4,9,9,'M');c.rect(x-1,y-1,3,3,'Y')
    d=round(2*sin(t*2*pi));line(c,[(18,16),(18,23+d)],'W',2);line(c,[(15,19),(21,19)],'W',2)
    c.outline();return c

SCHOOL_MEDIA={
 'camera':(frame_camera,'A recognizable camera has a glass lens and a brief shutter flash.'),
 'photo':(frame_photo,'A printed photograph develops into a permanent landscape image.'),
 'video':(frame_video,'Recorded moving footage plays with a progressing video timeline.'),
 'film':(frame_film,'A photographic film strip passes through a movie projector.'),
 'movie':(frame_movie,'A fictional scene unfolds on a large cinema screen before seated viewers.'),
 'tv':(frame_TV,'A home television displays two different channels.'),
 'drawing':(frame_drawing,'A pencil sketch of a tree develops through successive graphite strokes.'),
 'painting':(frame_painting,'A framed still-life painting depicts a vase of flowers.'),
}
