"""Individually authored music and musician illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_instrument(f,n):
    c=Canvas();t=f/n
    c.rect(7,48,66,23,'D');c.rect(10,51,60,17,'W')
    for i in range(1,10):c.rect(10+i*6,51,1,17,'N')
    for i in (0,1,3,4,5,7,8):c.rect(14+i*6,51,4,9,'K')
    line(c,[(8,20),(29,20),(32,34),(14,34),(14,26),(35,26)],'Y',4);poly(c,[(32,19),(45,12),(45,33),(32,27)],'O');c.rect(8,17,5,6,'N');c.rect(20,14,3,10,'Y');c.rect(25,14,3,10,'Y')
    poly(c,[(56,29),(51,25),(48,31),(51,38),(58,44),(66,38),(69,31),(65,25),(60,29)],'T');c.rect(56,7,5,32,'H');c.rect(53,5,11,6,'T');d=round(4*sin(t*2*pi));line(c,[(48,16+d),(73,40+d)],'N',2);c.outline();return c


def frame_drum(f,n):
    c=Canvas();t=f/n
    poly(c,[(13,31),(67,31),(67,59),(58,68),(22,68),(13,59)],'R');poly(c,[(13,30),(22,23),(58,23),(67,30),(58,38),(22,38)],'W');c.rect(17,58,46,5,'N');line(c,[(19,39),(29,58),(40,39),(51,58),(61,39)],'Y',3);c.rect(27,65,3,8,'D');c.rect(50,65,3,8,'D')
    for i in range(2):
        x=15+i*49;d=round(17*(.5+.5*sin(t*4*pi+i*pi)));line(c,[(x,7),(40+(i*2-1)*8,13+d)],'T',4);c.rect(37+(i*2-1)*8,11+d,6,5,'H')
    c.outline();return c


def frame_musician(f,n):
    c=Canvas();t=f/n
    c.rect(18,9,16,16,'E');c.rect(18,9,16,5,'h');c.rect(15,25,24,24,'B');c.rect(10,49,32,5,'H');c.rect(13,54,4,19,'H');c.rect(35,54,4,19,'H');line(c,[(19,48),(10,59),(11,70)],'D',6);line(c,[(31,48),(38,59),(36,70)],'D',6);poly(c,[(49,30),(42,35),(43,44),(37,50),(38,61),(48,68),(60,68),(69,61),(69,50),(63,44),(64,35),(57,30),(54,35)],'T');c.rect(51,7,5,48,'H');c.rect(48,6,11,8,'H');c.rect(47,55,14,3,'N');line(c,[(53,10),(53,65)],'W',1);c.rect(53,68,2,6,'D');line(c,[(36,30),(43,22),(52,21)],'E',4);d=round(7*sin(t*2*pi));line(c,[(17,31),(23,43),(35+d,44)],'E',4);line(c,[(29+d,44),(69+d//2,39)],'N',2);c.outline();return c


def frame_singing(f,n):
    c=Canvas();t=f/n
    poly(c,[(15,19),(19,8),(32,5),(47,9),(54,21),(49,43),(39,50),(25,49),(15,39)],'S');poly(c,[(14,21),(15,10),(26,4),(43,5),(54,16),(50,22),(40,15),(24,16),(20,25)],'H');c.rect(23,26,4,3,'D');c.rect(40,26,4,3,'D');h=3+round(6*(.5+.5*sin(t*6*pi)));c.rect(28,36,13,h,'r');c.rect(31,37,7,2,'W');poly(c,[(23,48),(42,48),(56,60),(60,73),(9,73),(12,60)],'P');line(c,[(48,64),(55,53),(51,43)],'S',5);line(c,[(48,44),(60,65)],'D',5);poly(c,[(43,35),(50,33),(55,37),(54,44),(47,47),(42,42)],'N')
    d=round(3*sin(t*2*pi));c.rect(62,11+d,3,16,'B');c.rect(62,11+d,10,3,'B');c.rect(57,25+d,8,6,'B');c.outline();return c


def frame_album(f,n):
    c=Canvas();t=f/n
    d=round(13*min(1,t*1.35));cx=37+d;cy=40;r=24
    poly(c,[(cx+round(r*cos(a*pi/32)),cy+round(r*sin(a*pi/32))) for a in range(64)],'D');poly(c,[(cx+round(9*cos(a*pi/16)),cy+round(9*sin(a*pi/16))) for a in range(32)],'Y');c.rect(cx-1,39,3,3,'K');c.rect(6,13,48,56,'P');c.rect(10,17,40,40,'C');poly(c,[(10,57),(25,30),(37,46),(50,28),(50,57)],'B');c.rect(13,61,31,3,'W');c.outline();return c


def frame_jazz(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'D');c.rect(8,64,64,7,'H');c.rect(16,12,17,16,'E');c.rect(12,9,24,6,'N');c.rect(18,5,14,6,'N');c.rect(14,28,23,27,'B');c.rect(21,29,6,13,'W');c.rect(18,55,7,15,'K');c.rect(28,55,7,15,'K');line(c,[(31,34),(40,42),(45,39)],'E',4);line(c,[(25,35),(35,49),(45,47)],'E',4);line(c,[(31,22),(44,24),(49,31),(48,55),(55,61),(63,55),(63,43)],'Y',6);poly(c,[(57,43),(69,43),(72,36),(54,36)],'O')
    for y in (35,41,47):c.rect(46,y,3,3,'W')
    d=round(3*sin(t*2*pi));c.rect(61,14+d,3,12,'C');c.rect(61,14+d,9,3,'C');c.rect(57,24+d,7,5,'C');c.outline();return c


def frame_pop(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'p');d=round(10*sin(t*2*pi));poly(c,[(12,5),(19,5),(40+d,68),(5,68)],'M');poly(c,[(61,5),(68,5),(75,68),(40-d,68)],'B');c.rect(32,14,15,16,'S');c.rect(31,12,17,6,'A');c.rect(29,30,22,22,'W');poly(c,[(30,52),(50,52),(58,72),(22,72)],'P');line(c,[(30,33),(18,28),(13,17)],'S',4);line(c,[(49,34),(56,27),(48,25)],'S',4);line(c,[(46,23),(56,30)],'D',4);c.rect(43,19,7,7,'N');c.rect(13,55,3,12,'Y');c.rect(9,64,7,5,'Y');c.rect(65,49,3,13,'Y');c.rect(60,59,8,5,'Y');c.outline();return c


def frame_folk(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(5,69,70,5,'T');c.rect(13,12,14,15,'S');c.rect(13,12,14,5,'H');c.rect(10,27,20,27,'G');c.rect(12,54,7,15,'D');c.rect(22,54,7,15,'D');poly(c,[(24,30),(29,25),(36,27),(37,33),(32,39),(25,37)],'T');line(c,[(32,31),(45,18)],'H',3);d=round(5*sin(t*2*pi));line(c,[(19,34),(29+d,41)],'S',4);line(c,[(24+d,43),(44+d,25)],'N',2);c.rect(53,12,13,15,'E');c.rect(53,12,13,5,'h');c.rect(48,27,23,27,'R');c.rect(51,54,7,15,'D');c.rect(62,54,7,15,'D');w=10+round(5*(.5+.5*sin(t*2*pi)));c.rect(41,32,8,19,'B');c.rect(49,33,w,17,'N')
    for x in range(50,49+w,3):c.rect(x,33,1,17,'D')
    c.rect(49+w,32,8,19,'B');c.rect(43,35,3,13,'W');c.outline();return c

FREE_MUSIC={
 'instrument':(frame_instrument,'A trumpet, violin and keyboard illustrate different musical instruments.'),
 'drum':(frame_drum,'Two drumsticks strike a cylindrical drum with tension cords.'),
 'musician':(frame_musician,'A seated cellist draws a bow across the strings.'),
 'singing':(frame_singing,'A singer changes mouth shapes while holding a microphone.'),
 'album':(frame_album,'A music record slides outward from an illustrated album sleeve.'),
 'jazz':(frame_jazz,'A saxophonist performs in a small jazz-club setting.'),
 'pop':(frame_pop,'A contemporary pop singer performs under coloured stage lights.'),
 'folk':(frame_folk,'Two acoustic musicians play fiddle and accordion in a traditional music setting.'),
}
